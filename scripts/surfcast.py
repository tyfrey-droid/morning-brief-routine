#!/usr/bin/env python3
"""surfcast: Sunset Cliffs surf forecast engine (stdlib only).

Shared by the morning brief (GitHub Action -> data/surfcast.json) and the SurfTV Pi.

Sources (all free, no keys):
  CDIP MOP v1.1 nearshore model (Scripps): per-spot wave height/period/direction at
      10 m depth, already corrected for island shadowing and refraction.
        _nowcast   buoy-driven estimate of conditions right now
        _forecast  10 days, NOAA WaveWatch III (GFS) boundary
        _ecmwf_fc  10 days, ECMWF boundary  -> second opinion / confidence
  NDBC 46232 Point Loma South (CDIP 191): measured swell vs wind-wave split, water temp
  NWS hourly gridpoint forecast at the Cliffs: wind
  NOAA CO-OPS 9410230 La Jolla: tide predictions + water temp
  NWS San Diego Surf Zone Forecast (SRF): official surf range, rip risk, alerts

Method notes live in SURF-FORECASTING.md (brief repo) / README (SurfTV).
"""
import json
import math
import re
import statistics
import sys
import time
import urllib.request
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Los_Angeles")
UA = "surfcast/1.0 (personal surf report; github.com/tyfrey-droid/morning-brief-routine)"
CDIP = "https://thredds.cdip.ucsd.edu/thredds/dodsC/cdip/model/MOP_alongshore"
LAT, LON = 32.716, -117.257  # Sunset Cliffs, below Point Loma Nazarene

# Spot rules: tide in ft MLLW, size in ft (wave face), swell "from" directions in degrees.
# Sources: surfspots.co, American Surf Magazine and Surfline spot guides, local knowledge.
# Tune these to your own experience; they drive the fit score only.
SPOTS = [
    {"name": "New Break", "mop": "D0308", "dir": (200, 300), "best_dir": (250, 285),
     "size": (4, 12), "tide": (-0.5, 2.0), "tide_move": "falling",
     "note": "Right over a shallow ledge; wants real size, low tide on the drop"},
    {"name": "Ab", "mop": "D0311", "dir": (245, 315), "best_dir": (260, 295),
     "size": (3, 8), "tide": (1.0, 3.0), "tide_move": "rising",
     "note": "Mostly lefts; mid tide rising; low tide can section"},
    {"name": "Sub", "mop": "D0312", "dir": (235, 305), "best_dir": (255, 290),
     "size": (2, 7), "tide": (1.0, 3.0), "tide_move": "rising",
     "note": "Right plus the Bowl left inside; mid tide rising"},
    {"name": "The Boil", "mop": "D0318", "dir": (180, 245), "best_dir": (195, 225),
     "size": (3, 7), "tide": (0.5, 3.0), "tide_move": "rising",
     "note": "Novelty wave at the south end of Garbage; summer south swells, rising tide"},
]
DEFAULT_CAL = 0.85  # size calibration multiplier; tune after a few sessions

COMPASS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
           "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
COMPASS_DEG = {n: i * 22.5 for i, n in enumerate(COMPASS)}


def compass(deg):
    return "" if deg is None else COMPASS[int((deg % 360) / 22.5 + 0.5) % 16]


# ------------------------------------------------------------------ http


def fetch(url, timeout=30, tries=2):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA,
                                                       "Accept": "application/geo+json, */*"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # network errors are reported, not fatal
            last = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"{url.split('?')[0]}: {last}")


# ------------------------------------------------------------------ parsers


def parse_opendap_ascii(text):
    """Parse a THREDDS OPeNDAP .ascii response into {name: list|float}."""
    body = text.split("-" * 20, 1)[-1]
    out, cur = {}, None
    for line in body.splitlines():
        line = line.strip()
        if not line:
            cur = None
            continue
        m = re.match(r"^(\w+)\[\d+\]$", line)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        m = re.match(r"^(\w+),\s*(-?[\d.eE+-]+)$", line)
        if m and cur is None:
            out[m.group(1)] = float(m.group(2))
            continue
        if cur:
            out[cur] += [float(x) for x in line.split(",") if x.strip()]
    return out


def mop_forecast(mop, kind):
    """kind: 'forecast' (WW3/GFS) or 'ecmwf_fc'. Returns list of points and metadata."""
    d = parse_opendap_ascii(fetch(
        f"{CDIP}/{mop}_{kind}.nc.ascii?waveTime,waveHs,waveTp,waveDp,"
        "metaLatitude,metaLongitude,metaWaterDepth,metaShoreNormal"))
    pts = []
    for t, hs, tp, dp in zip(d["waveTime"], d["waveHs"], d["waveTp"], d["waveDp"]):
        if hs < 0 or tp <= 0:
            continue
        pts.append({"ts": t, "hs": hs, "tp": tp, "dp": dp})
    meta = {"lat": d.get("metaLatitude"), "lon": d.get("metaLongitude"),
            "depth": d.get("metaWaterDepth") or 10.0, "normal": d.get("metaShoreNormal")}
    return pts, meta


def mop_nowcast(mop, hours=6):
    dds = fetch(f"{CDIP}/{mop}_nowcast.nc.dds")
    n = int(re.search(r"waveTime\[waveTime = (\d+)\]", dds).group(1))
    a, b = max(0, n - hours), n - 1
    d = parse_opendap_ascii(fetch(
        f"{CDIP}/{mop}_nowcast.nc.ascii?waveTime[{a}:1:{b}],waveHs[{a}:1:{b}],"
        f"waveTp[{a}:1:{b}],waveDp[{a}:1:{b}]"))
    pts = [{"ts": t, "hs": hs, "tp": tp, "dp": dp}
           for t, hs, tp, dp in zip(d["waveTime"], d["waveHs"], d["waveTp"], d["waveDp"])
           if hs >= 0 and tp > 0]
    return pts[-1] if pts else None


def _num(v):
    try:
        return None if v in (None, "MM", "N/A") else float(v)
    except ValueError:
        return None


def ndbc_rows(text):
    lines = [l for l in text.splitlines() if l.strip()]
    head = lines[0].lstrip("#").split()
    rows = []
    for l in lines:
        if l.startswith("#"):
            continue
        d = dict(zip(head, l.split()))
        d["ts"] = datetime(int(d["YY"]), int(d["MM"]), int(d["DD"]), int(d["hh"]),
                           int(d["mm"]), tzinfo=timezone.utc).timestamp()
        rows.append(d)
    return rows


def buoy_46232():
    """Latest measured swell / wind-wave split and water temp at Point Loma South."""
    out = {"station": "46232 Point Loma South"}
    rows = ndbc_rows(fetch("https://www.ndbc.noaa.gov/data/realtime2/46232.spec"))
    for d in rows[:6]:
        if _num(d.get("WVHT")) is not None:
            wv, sw, ww = _num(d["WVHT"]), _num(d.get("SwH")), _num(d.get("WWH"))
            out.update(observed=d["ts"], wave_ft=wv * 3.281, swell_ft=sw and sw * 3.281,
                       swell_s=_num(d.get("SwP")), swell_dir=d.get("SwD"),
                       wind_wave_ft=ww and ww * 3.281, wind_wave_s=_num(d.get("WWP")),
                       steepness=d.get("STEEPNESS"), mean_dir=_num(d.get("MWD")))
            if sw is not None and wv:
                out["swell_share"] = round(min(1.0, (sw * sw) / (wv * wv)), 2)
            break
    try:
        for d in ndbc_rows(fetch("https://www.ndbc.noaa.gov/data/realtime2/46232.txt"))[:6]:
            if _num(d.get("WTMP")) is not None:
                out["water_f"] = round(_num(d["WTMP"]) * 9 / 5 + 32, 1)
                break
    except Exception:
        pass
    return out


def quality(b):
    """Stormsurf-style read of swell cleanliness from the buoy's spectral split."""
    if not b or b.get("swell_s") is None:
        return None
    share, per = b.get("swell_share"), b.get("swell_s")
    if per >= 13 and share is not None and share >= 0.7:
        return "clean groundswell"
    if per >= 13 and share is not None and share >= 0.4:
        return "groundswell with some wind chop mixed in"
    if per >= 10:
        return "mixed swell and wind waves"
    return "short-period wind swell (choppy, weak)"


def nws_wind_hourly(lat=LAT, lon=LON):
    pts = json.loads(fetch(f"https://api.weather.gov/points/{lat},{lon}"))
    url = pts["properties"]["forecastHourly"]
    periods = json.loads(fetch(url))["properties"]["periods"]
    out = []
    for p in periods[:168]:
        ts = datetime.fromisoformat(p["startTime"]).timestamp()
        speeds = [float(x) for x in re.findall(r"\d+", p.get("windSpeed") or "")]
        out.append({"ts": ts, "mph": max(speeds) if speeds else None,
                    "dir": COMPASS_DEG.get((p.get("windDirection") or "").strip()),
                    "dir_txt": p.get("windDirection"), "sky": p.get("shortForecast")})
    return out


def openmeteo_wind_hourly(lat=LAT, lon=LON):
    d = json.loads(fetch(
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&hourly=wind_speed_10m,wind_direction_10m&wind_speed_unit=mph&timezone=UTC"
        "&forecast_days=4"))["hourly"]
    return [{"ts": datetime.fromisoformat(t).replace(tzinfo=timezone.utc).timestamp(),
             "mph": s, "dir": dr, "dir_txt": compass(dr)}
            for t, s, dr in zip(d["time"], d["wind_speed_10m"], d["wind_direction_10m"])]


def noaa_tides(station="9410230", days=4):
    base = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"
    begin = (datetime.now(timezone.utc) - timedelta(hours=12)).strftime("%Y%m%d %H:%M")
    q = (f"?application=surfcast&datum=MLLW&station={station}&time_zone=gmt&units=english"
         f"&format=json&begin_date={begin.replace(' ', '%20')}&range={24 * days + 12}"
         "&product=predictions")

    def parse(js):
        d = json.loads(js)
        if "error" in d:
            raise RuntimeError(d["error"])
        return [{"ts": datetime.strptime(p["t"], "%Y-%m-%d %H:%M").replace(
                    tzinfo=timezone.utc).timestamp(), "ft": float(p["v"]),
                 **({"type": p["type"]} if "type" in p else {})}
                for p in d["predictions"]]

    curve = parse(fetch(base + q + "&interval=h"))
    hilo = parse(fetch(base + q.replace(f"range={24 * days + 12}", "range=264")
                       + "&interval=hilo"))
    return curve, hilo


def noaa_water_temp(station="9410230"):
    d = json.loads(fetch(
        "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=water_temperature"
        f"&date=latest&station={station}&units=english&time_zone=gmt&format=json"
        "&application=surfcast"))
    return float(d["data"][0]["v"])


def nws_srf():
    """NWS San Diego Surf Zone Forecast, San Diego County Coastal Areas block."""
    text = fetch("https://tgftp.nws.noaa.gov/data/raw/fz/fzus56.ksgx.srf.sgx.txt")
    m = re.search(r"San Diego County Coastal Areas-.*?(?=\$\$)", text, re.S)
    if not m:
        raise RuntimeError("San Diego block not found")
    block = m.group(0)
    issued = re.search(r"\d{3,4} [AP]M P[SD]T \w{3} \w{3} \d{1,2} \d{4}", block)
    def _case(a):
        a = re.sub(r"\b(am|pm|pst|pdt)\b", lambda m: m.group(1).upper(), a.strip().capitalize())
        return re.sub(r"\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
                      lambda m: m.group(1).capitalize(), a)
    alerts = [_case(a) for a in re.findall(r"^\.\.\.(.+?)\.\.\.\s*$", block, re.M)]
    periods, cur = [], None
    for line in block.splitlines():
        h = re.match(r"^\.([A-Z][A-Z /]+?)\.\.\.\s*(.*)$", line)
        if h and not line.startswith("..."):
            cur = {"label": h.group(1).title()}
            periods.append(cur)
            continue
        f = re.match(r"^([A-Za-z][A-Za-z* ]+?)\.{2,}(.+)$", line)
        if f and cur is not None:
            k = f.group(1).strip(" *").lower()
            v = f.group(2).strip().rstrip(".")
            key = {"rip current risk": "rip", "surf height": "surf",
                   "water temperature": "water", "remarks": "remarks"}.get(k)
            if key:
                cur[key] = v
            elif cur.get("_last") == "remarks":
                pass
            cur["_last"] = key
        elif line.strip().startswith("&&") or line.strip().lower().startswith("rip current risks"):
            if cur is not None:
                cur["_last"] = None
            cur = None  # end of forecast periods; definitions follow
        elif cur is not None and cur.get("_last") == "remarks" and line.strip() \
                and not line.startswith("."):
            cur["remarks"] = (cur.get("remarks", "") + " " + line.strip()).strip()
    for p in periods:
        p.pop("_last", None)
    periods = [p for p in periods if "surf" in p]
    return {"issued": issued.group(0) if issued else None, "alerts": alerts,
            "periods": periods, "text": re.sub(r"\n{3,}", "\n\n", block.strip())[:3500]}


# ------------------------------------------------------------------ physics


def breaker_height_m(hs, tp, depth=10.0):
    """Significant breaker height from a nearshore Hs (m) at `depth` (m).

    Reverse-shoal to a deep-water equivalent with linear wave theory, then
    Komar & Gaudza (1972): Hb = 0.39 g^0.2 (T H0^2)^0.4.
    """
    g = 9.81
    w = 2 * math.pi / tp
    k = w * w / g
    for _ in range(60):  # dispersion: w^2 = g k tanh(k h)
        k = w * w / (g * math.tanh(k * depth))
    kh = k * depth
    n = 0.5 * (1 + 2 * kh / math.sinh(2 * kh))
    cg = n * w / k
    cg0 = g * tp / (4 * math.pi)
    h0 = hs / math.sqrt(cg0 / cg)
    return 0.39 * g ** 0.2 * (tp * h0 * h0) ** 0.4


def face_range_ft(hs, tp, depth=10.0, cal=DEFAULT_CAL):
    """(low, high) set-wave face height in feet."""
    mid = breaker_height_m(hs, tp, depth) * 3.281 * cal
    return max(0, round(mid * 0.8)), max(1, round(mid * 1.25)), mid


def fmt_range(lo, hi):
    if hi <= 1:
        return "flat to 1 ft"
    return f"{lo}–{hi} ft" if lo != hi else f"{lo} ft"


def size_words(mid):
    """Plain-language size for a ~5'9\" surfer."""
    for lim, w in [(1.5, "flat to ankle"), (2.5, "knee to thigh"), (3.5, "waist high"),
                   (4.5, "chest high"), (5.5, "head high"), (7.5, "overhead"),
                   (10, "well overhead"), (15, "double overhead"), (99, "triple overhead+")]:
        if mid < lim:
            return w
    return "huge"


# ------------------------------------------------------------------ scoring


def angdiff(a, b):
    return abs((a - b + 180) % 360 - 180)


def wind_kind(wdir, mph, normal):
    if mph is None or wdir is None:
        return "unknown"
    if mph < 4:
        return "glassy"
    land = (normal + 180) % 360
    d = angdiff(wdir, land)
    if d <= 50:
        return "offshore"
    if d >= 130:
        return "onshore"
    if 280 <= wdir <= 345 and mph <= 10:
        return "light NW (kelp-groomed)"
    return "cross-shore"


def wind_score(kind, mph):
    if kind in ("glassy",):
        return 1.0
    if kind == "offshore":
        return 1.0 if mph <= 18 else 0.75
    if kind.startswith("light NW"):
        return 0.8
    if kind == "cross-shore":
        return 0.7 if mph <= 8 else 0.45
    if kind == "onshore":
        return 0.55 if mph <= 6 else 0.3 if mph <= 12 else 0.15
    return 0.7


def in_window(dp, win):
    lo, hi = win
    return lo <= dp <= hi


def score_hour(spot, face_mid, dp, tide_ft, tide_dir, wkind, wmph):
    lo, hi = spot["size"]
    if face_mid < lo:
        s_size = max(0.0, 1 - (lo - face_mid) / lo)
    elif face_mid > hi:
        s_size = max(0.2, 1 - (face_mid - hi) / hi)
    else:
        s_size = 1.0
    if in_window(dp, spot["best_dir"]):
        s_dir = 1.0
    elif in_window(dp, spot["dir"]):
        s_dir = 0.85
    elif min(angdiff(dp, spot["dir"][0]), angdiff(dp, spot["dir"][1])) <= 15:
        s_dir = 0.55
    else:
        s_dir = 0.25
    tlo, thi = spot["tide"]
    off = max(0.0, tlo - tide_ft, tide_ft - thi)
    s_tide = max(0.2, 1 - off / 1.5)
    if tide_dir and tide_dir != spot["tide_move"]:
        s_tide *= 0.85
    s_wind = wind_score(wkind, wmph or 0)
    return s_size * s_dir * s_tide * s_wind


def label(score):
    return ("good" if score >= 0.7 else "fair" if score >= 0.45
            else "marginal" if score >= 0.25 else "poor")


# ------------------------------------------------------------------ helpers


def interp(series, ts, key):
    """Linear interpolation of series[key] at ts (series sorted by ts)."""
    if not series:
        return None
    if ts <= series[0]["ts"]:
        return series[0][key]
    for a, b in zip(series, series[1:]):
        if a["ts"] <= ts <= b["ts"]:
            if a[key] is None or b[key] is None:
                return a[key] if a[key] is not None else b[key]
            f = (ts - a["ts"]) / (b["ts"] - a["ts"])
            return a[key] + f * (b[key] - a[key])
    return series[-1][key]


def nearest(series, ts, key, max_gap=3 * 3600):
    best = min(series, key=lambda p: abs(p["ts"] - ts), default=None)
    if best is None or abs(best["ts"] - ts) > max_gap:
        return None
    return best[key]


def sun_times(day, lat=LAT, lon=LON):
    """Approximate sunrise/sunset (NOAA general solar position equations)."""
    n = day.timetuple().tm_yday
    g = 2 * math.pi / 365 * (n - 1)
    eqt = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                    - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    decl = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g)
            - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
            - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    la = math.radians(lat)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(decl))
                                - math.tan(la) * math.tan(decl)))
    base = datetime(day.year, day.month, day.day, tzinfo=timezone.utc)
    rise = base + timedelta(minutes=720 - 4 * (lon + ha) - eqt)
    sset = base + timedelta(minutes=720 - 4 * (lon - ha) - eqt)
    return rise.astimezone(TZ), sset.astimezone(TZ)


def fmt_t(ts, short=False):
    t = datetime.fromtimestamp(ts, TZ)
    s = t.strftime("%I:%M %p").lstrip("0")
    if short:
        s = s.replace(":00", "").replace(" AM", "a").replace(" PM", "p")
    return s


# ------------------------------------------------------------------ build


def build(spots=None, cal=DEFAULT_CAL, now=None, log=print):
    now = now or time.time()
    spots = spots or SPOTS
    status, out = {}, {"generated_utc": datetime.fromtimestamp(now, timezone.utc).isoformat(),
                       "location": "Sunset Cliffs, San Diego", "calibration": cal}

    def attempt(name, fn, *a):
        try:
            r = fn(*a)
            status[name] = "ok"
            return r
        except Exception as e:
            status[name] = f"failed: {e}"
            log(f"surfcast: {name} failed: {e}")
            return None

    buoy = attempt("buoy_46232", buoy_46232)
    wind = attempt("wind_nws", nws_wind_hourly) or attempt("wind_open_meteo",
                                                           openmeteo_wind_hourly) or []
    tides = attempt("tides_9410230", noaa_tides)
    curve, hilo = tides if tides else ([], [])
    srf = attempt("nws_srf", nws_srf)
    wt_pier = attempt("water_9410230", noaa_water_temp)

    # Water temperature: median of independent readings; flag disagreement
    readings = {}
    if buoy and buoy.get("water_f") is not None:
        readings["buoy 46232"] = buoy["water_f"]
    if wt_pier is not None:
        readings["Scripps Pier"] = wt_pier
    if srf:
        for p in srf["periods"]:
            nums = [float(x) for x in re.findall(r"\d+", p.get("water", ""))]
            if nums:
                readings["NWS forecast"] = sum(nums) / len(nums)
                break
    water = None
    if readings:
        vals = list(readings.values())
        water = {"f": round(statistics.median(vals)), "readings": readings,
                 "agree": max(vals) - min(vals) <= 4}

    out["buoy"] = buoy and dict(buoy, quality=quality(buoy))
    out["water"] = water
    out["nws_srf"] = srf
    out["tides"] = {"station": "9410230 La Jolla (Scripps Pier)",
                    "hilo": [h for h in hilo if h["ts"] >= now - 3 * 3600]}

    def tide_at(ts):
        if not curve:
            return None, None
        ft = interp(curve, ts, "ft")
        nxt = interp(curve, ts + 1800, "ft")
        return ft, ("rising" if nxt > ft else "falling")

    # ---- per spot
    days_local = [(datetime.fromtimestamp(now, TZ) + timedelta(days=i)).date() for i in range(10)]
    suns = {d: sun_times(d) for d in days_local}
    spot_out, all_daily = [], {}
    for sp in spots:
        gfs = attempt(f"mop_{sp['mop']}_gfs", mop_forecast, sp["mop"], "forecast")
        ecm = attempt(f"mop_{sp['mop']}_ecmwf", mop_forecast, sp["mop"], "ecmwf_fc")
        nowc = attempt(f"mop_{sp['mop']}_nowcast", mop_nowcast, sp["mop"])
        if not gfs and not ecm:
            spot_out.append({"name": sp["name"], "error": "no model data"})
            continue
        meta = (gfs or ecm)[1]
        normal, depth = meta["normal"] or 265.0, meta["depth"] or 10.0
        g_pts = (gfs or (None, None))[0] or []
        e_pts = (ecm or (None, None))[0] or []
        base = g_pts or e_pts

        def blend(ts):
            vals, tps, dps = [], [], []
            for pts in (g_pts, e_pts):
                h = nearest(pts, ts, "hs") if pts else None
                if h is not None:
                    vals.append(h)
                    tps.append(nearest(pts, ts, "tp"))
                    dps.append(nearest(pts, ts, "dp"))
            if not vals:
                return None
            hs = sum(vals) / len(vals)
            spread = (max(vals) - min(vals)) / hs if len(vals) == 2 and hs > 0 else None
            # period/direction from the bigger member (it carries the dominant swell)
            i = vals.index(max(vals))
            return {"hs": hs, "tp": tps[i], "dp": dps[i], "spread": spread, "n": len(vals)}

        # now
        if nowc and now - nowc["ts"] < 4 * 3600:
            cur = {"hs": nowc["hs"], "tp": nowc["tp"], "dp": nowc["dp"], "src": "CDIP nowcast"}
        else:
            b = blend(now)
            cur = b and {"hs": b["hs"], "tp": b["tp"], "dp": b["dp"], "src": "model"}
        sp_now = None
        if cur:
            lo, hi, mid = face_range_ft(cur["hs"], cur["tp"], depth, cal)
            w_mph = nearest(wind, now, "mph") if wind else None
            w_dir = nearest(wind, now, "dir") if wind else None
            wk = wind_kind(w_dir, w_mph, normal)
            t_ft, t_dir = tide_at(now)
            sc = score_hour(sp, mid, cur["dp"], t_ft if t_ft is not None else 2.0, t_dir,
                            wk, w_mph)
            sp_now = {"face": [lo, hi], "face_txt": fmt_range(lo, hi), "words": size_words(mid),
                      "period_s": round(cur["tp"]), "dir_deg": round(cur["dp"]),
                      "dir": compass(cur["dp"]), "wind": wk, "wind_mph": w_mph,
                      "wind_dir": nearest(wind, now, "dir_txt") if wind else None,
                      "tide_ft": t_ft and round(t_ft, 1), "tide_dir": t_dir,
                      "score": round(sc, 2), "rating": label(sc), "src": cur["src"]}

        # hourly daylight scoring for the next 3 days -> best windows
        windows = []
        for d in days_local[:3]:
            rise, sset = suns[d]
            t = rise.replace(minute=0, second=0, microsecond=0) + timedelta(hours=1)
            hours = []
            while t < sset:
                ts = t.timestamp()
                if ts >= now - 1800:
                    b = blend(ts)
                    if b:
                        lo, hi, mid = face_range_ft(b["hs"], b["tp"], depth, cal)
                        w_mph = nearest(wind, ts, "mph") if wind else None
                        w_dir = nearest(wind, ts, "dir") if wind else None
                        wk = wind_kind(w_dir, w_mph, normal)
                        t_ft, t_dir = tide_at(ts)
                        sc = score_hour(sp, mid, b["dp"], t_ft if t_ft is not None else 2.0,
                                        t_dir, wk, w_mph)
                        hours.append({"ts": ts, "score": sc, "lo": lo, "hi": hi, "mid": mid,
                                      "tp": b["tp"], "dp": b["dp"], "wind": wk, "mph": w_mph,
                                      "tide": t_ft, "tide_dir": t_dir})
                t += timedelta(hours=1)
            if not hours:
                continue
            # best contiguous run of hours within 0.1 of the day's best score
            best = max(h["score"] for h in hours)
            i = max(range(len(hours)), key=lambda k: hours[k]["score"])
            a = b2 = i
            while a > 0 and hours[a - 1]["score"] >= best - 0.1:
                a -= 1
            while b2 < len(hours) - 1 and hours[b2 + 1]["score"] >= best - 0.1:
                b2 += 1
            run = hours[a:b2 + 1]
            pk = hours[i]
            windows.append({
                "date": d.isoformat(), "day": d.strftime("%a"),
                "start": fmt_t(run[0]["ts"], True), "end": fmt_t(run[-1]["ts"] + 3600, True),
                "start_ts": run[0]["ts"], "score": round(best, 2), "rating": label(best),
                "face_txt": fmt_range(pk["lo"], pk["hi"]), "words": size_words(pk["mid"]),
                "period_s": round(pk["tp"]), "dir": compass(pk["dp"]),
                "wind": pk["wind"], "wind_mph": pk["mph"],
                "tide_ft": pk["tide"] and round(pk["tide"], 1), "tide_dir": pk["tide_dir"]})

        # daily daylight max for 10 days
        daily = []
        for d in days_local:
            rise, sset = suns[d]
            pts = [p for p in base if rise.timestamp() <= p["ts"] <= sset.timestamp()]
            if not pts:
                continue
            bl = [blend(p["ts"]) for p in pts]
            bl = [x for x in bl if x]
            if not bl:
                continue
            top = max(bl, key=lambda x: face_range_ft(x["hs"], x["tp"], depth, cal)[2])
            lo, hi, mid = face_range_ft(top["hs"], top["tp"], depth, cal)
            spreads = [x["spread"] for x in bl if x["spread"] is not None]
            daily.append({"date": d.isoformat(), "lo": lo, "hi": hi, "mid": round(mid, 1),
                          "period_s": round(top["tp"]), "dir": compass(top["dp"]),
                          "dir_deg": round(top["dp"]),
                          "spread": round(max(spreads), 2) if spreads else None})
        all_daily[sp["name"]] = daily

        # swell events: new long-period energy arriving, or local wind swell
        events, prev = [], None
        for p in base:
            if p["ts"] < now - 3 * 3600:
                prev = p
                continue
            if prev and p["tp"] >= 15 and p["tp"] - prev["tp"] >= 3:
                events.append({"ts": p["ts"], "kind": "new long-period swell",
                               "period_s": round(p["tp"]), "dir": compass(p["dp"])})
            if prev and p["tp"] < 10 and p["hs"] > 1.2 and prev["tp"] >= 10:
                events.append({"ts": p["ts"], "kind": "short-period storm/wind swell",
                               "period_s": round(p["tp"]), "dir": compass(p["dp"])})
            prev = p
        for e in events:
            e["when"] = datetime.fromtimestamp(e["ts"], TZ).strftime("%a ") + fmt_t(e["ts"], True)

        spot_out.append({"name": sp["name"], "mop": sp["mop"], "note": sp["note"],
                         "shore_normal": normal, "now": sp_now, "best_windows": windows,
                         "events": events[:4]})
    out["spots"] = spot_out

    # ---- area outlook: max of spots each day, with model agreement -> confidence
    outlook = []
    for i, d in enumerate(days_local):
        rows = [r for daily in all_daily.values() for r in daily if r["date"] == d.isoformat()]
        if not rows:
            continue
        top = max(rows, key=lambda r: r["mid"])
        spread = top["spread"]
        if spread is None:
            conf = "medium" if i <= 2 else "low"
        elif i <= 2:
            conf = "high" if spread <= 0.25 else "medium"
        elif i <= 5:
            conf = "medium" if spread <= 0.25 else "low"
        else:
            conf = "low"
        outlook.append({"date": d.isoformat(), "day": "Today" if i == 0 else d.strftime("%a"),
                        "lo": top["lo"], "hi": top["hi"], "words": size_words(top["mid"]),
                        "period_s": top["period_s"], "dir": top["dir"],
                        "models_spread": spread, "confidence": conf})
    out["outlook"] = outlook

    # ---- wind summary for the next 3 mornings (dawn patrol)
    mornings = []
    for d in days_local[:3]:
        rise, _ = suns[d]
        ts = rise.timestamp() + 3600
        if wind and ts > now - 3600:
            mornings.append({"day": d.strftime("%a"), "mph": nearest(wind, ts, "mph"),
                             "dir": nearest(wind, ts, "dir_txt"),
                             "kind": wind_kind(nearest(wind, ts, "dir"),
                                               nearest(wind, ts, "mph"), 265)})
    out["dawn_wind"] = mornings
    out["sun"] = {d.isoformat(): [suns[d][0].strftime("%H:%M"), suns[d][1].strftime("%H:%M")]
                  for d in days_local[:3]}
    out["status"] = status
    return out


def main(argv):
    path = argv[1] if len(argv) > 1 else "-"
    data = build(log=lambda m: print(m, file=sys.stderr))
    js = json.dumps(data, indent=1, default=str)
    if path == "-":
        print(js)
    else:
        with open(path, "w") as f:
            f.write(js + "\n")
        ok = sum(1 for v in data["status"].values() if v == "ok")
        print(f"wrote {path}: {ok}/{len(data['status'])} sources ok", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv)
