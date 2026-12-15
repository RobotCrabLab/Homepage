"""Draw the Monterey Bay chart (_includes/bay-chart.svg).
Shoreline: GSHHG full resolution (from the basemap-data-hires package). The depth contours are
stylised: a shelf that deepens away from the real shore, cut by canyons along their real courses.
Usage: pip install basemap-data-hires numpy scipy contourpy matplotlib; python3 bay.py DATA_DIR OUT
"""
import sys, numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d as gf, distance_transform_edt as edt
from contourpy import contour_generator
from matplotlib.path import Path
D, OUT = sys.argv[1], sys.argv[2]
W, H = 1440, 640
S = 12.6                                   # pixels per km
LON0, LAT0, X0, Y0 = -121.790, 36.806, 1318, 300   # Moss Landing, and where it sits
KX = 111.32*np.cos(np.radians(36.8)); KY = 110.98
px = lambda lon, lat: (X0+(np.asarray(lon)-LON0)*KX*S, Y0-(np.asarray(lat)-LAT0)*KY*S)
polys = []
dat = open(D+'/gshhs_f.dat', 'rb')
for line in open(D+'/gshhsmeta_f.dat'):
    t = line.split()
    if t[0] != '1': continue
    s, n = float(t[3]), float(t[4])
    if n < 36.2 or s > 37.4: continue
    dat.seek(int(t[5])); b = np.frombuffer(dat.read(int(t[6])), '<f4').reshape(-1, 2).astype(float)
    lon = np.where(b[:, 0] > 180, b[:, 0]-360, b[:, 0])
    if lon.max() < -123 or lon.min() > -121: continue
    if len(b) < 2000: continue             # skip offshore rocks
    polys.append(np.column_stack([lon, b[:, 1]]))
print([len(p) for p in polys])
P = polys[0]
# the stretch of shore from north of Davenport to south of Point Lobos
m = (P[:, 1] > 36.40) & (P[:, 1] < 37.20) & (P[:, 0] < -121.70) & (P[:, 0] > -122.6)
idx = np.where(m)[0]; runs = np.split(idx, np.where(np.diff(idx) > 1)[0]+1)
run = max(runs, key=len); c = P[run]
if c[0, 1] < c[-1, 1]: c = c[::-1]         # north to south
X, Y = px(c[:, 0], c[:, 1])
print(len(c), c[0], c[-1], 'x', X.min(), X.max())
# even spacing, then a light smooth so it reads as a drawn line
d = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]; u = np.arange(0, d[-1], 1.5)
X, Y = np.interp(u, d, X), np.interp(u, d, Y)
X, Y = gf(X, 1.6), gf(Y, 1.6)
poly = np.vstack([np.column_stack([X, Y]), [[2400, Y[-1]], [2400, Y[0]]]])
g = 4.
x, y = np.meshgrid(np.arange(-40, W+41, g), np.arange(-40, H+41, g))
land = Path(poly).contains_points(np.column_stack([x.ravel(), y.ravel()])).reshape(x.shape)
# distance needs the shore beyond the frame too
bx, by = np.meshgrid(np.arange(-40, W+641, g), np.arange(-440, H+441, g))
bl = Path(poly).contains_points(np.column_stack([bx.ravel(), by.ravel()])).reshape(bx.shape)
dist = edt(~bl)*g; dist = dist[100:100+x.shape[0], :x.shape[1]]
rng = np.random.default_rng(4)
def noise(s):
    n = gaussian_filter(rng.normal(size=x.shape), s); return n/n.std()
dep = dist*0.27+np.maximum(dist-250, 0)*0.45+5*noise(12)*np.clip(dist/200, 0, 1)+1.4*noise(5)*np.clip(dist/100, 0, 1)
def canyon(pts, w0, w1, d0, d1, pw=.75):
    """Deepen the sea along a course of lon,lat points, widening from w0 to w1."""
    global dep
    a, b = px([p[0] for p in pts], [p[1] for p in pts])
    s = np.r_[0, np.cumsum(np.hypot(np.diff(a), np.diff(b)))]; q = np.arange(0, s[-1], 5.)
    a, b = gf(np.interp(q, s, a), 5, mode='nearest'), gf(np.interp(q, s, b), 5, mode='nearest')
    t = q/q[-1]; best = np.zeros_like(x)
    for i in range(len(q)):
        w = w0+(w1-w0)*t[i]
        best = np.maximum(best, (d0+(d1-d0)*t[i]**pw)*np.exp(-((x-a[i])**2+(y-b[i])**2)/w**2))
    dep = dep+best*np.clip(dist/14, 0, 1)
# Monterey Canyon, Soquel Canyon, Carmel Canyon
canyon([(-121.795,36.804),(-121.83,36.797),(-121.87,36.793),(-121.90,36.783),(-121.94,36.790),(-121.975,36.775),(-122.00,36.745),(-122.04,36.735),(-122.07,36.705),(-122.10,36.715),(-122.15,36.700),(-122.22,36.680),(-122.32,36.655),(-122.45,36.62),(-122.62,36.58),(-122.8,36.55)], 13, 105, 22, 340, .8)
canyon([(-121.965,36.862),(-121.975,36.835),(-121.995,36.805),(-122.015,36.765)], 9, 20, 12, 62)
canyon([(-121.938,36.530),(-121.965,36.540),(-121.99,36.575),(-122.02,36.615),(-122.07,36.655)], 8, 22, 16, 70)
dep[land] = -1
dep = gaussian_filter(dep, 1.1); dep[land] = -1
cg = contour_generator(x, y, dep)
def curve(l, fill=False):
    c = np.allclose(l[0], l[-1])
    edge = (l[:, 0] < -38) | (l[:, 0] > W+38) | (l[:, 1] < -38) | (l[:, 1] > H+38)
    q = np.column_stack([gf(l[:, k], 2.6, mode='wrap' if c else 'nearest') for k in (0, 1)])
    q = np.where(edge[:, None], l, q)[::5]; q = np.vstack([q, q[0] if c else l[-1]]); m = (q[:-1]+q[1:])/2
    return f'M{q[0][0]:.0f} {q[0][1]:.0f}'+''.join(f'Q{a:.0f} {b:.0f} {e:.0f} {f:.0f}' for (a, b), (e, f) in zip(q[:-1], m))+f'L{q[-1][0]:.0f} {q[-1][1]:.0f}'+('Z' if fill else '')
vis = lambda l: len(l) >= 22 and l[:, 0].max() > 500 and not (len(l) < 90 and np.allclose(l[0], l[-1]))
def lines(v): return ''.join(curve(l) for l in cg.lines(v) if vis(l))
def fill(lo, hi):
    o = ''
    for pts, codes in zip(*cg.filled(lo, hi)):
        for q in np.split(pts, np.where(codes == 1)[0][1:]):
            if len(q) >= 22: o += curve(q, True)
    return o
k = np.column_stack([X, Y]); keep = (k[:, 1] > -60) & (k[:, 1] < H+60); k = k[keep]
# drop near-straight points so the shore stays crisp but small
def rdp(p, eps):
    if len(p) < 3: return p
    a, b = p[0], p[-1]; n = np.hypot(*(b-a)) or 1
    dd = np.abs((b[0]-a[0])*(a[1]-p[:, 1])-(a[0]-p[:, 0])*(b[1]-a[1]))/n; i = dd.argmax()
    return np.vstack([rdp(p[:i+1], eps)[:-1], rdp(p[i:], eps)]) if dd[i] > eps else np.vstack([a, b])
k = rdp(k, .35); print('shore points', len(k))
shore = 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in k)+f'L1500 {k[-1][1]:.0f}L1500 {k[0][1]:.0f}Z'
L = [10, 20, 35, 50, 75, 100, 130, 160, 200, 240, 290, 340, 400, 460]
# the shallows run a little under the land so no gap shows along the shore
# Santa Cruz: the point on the shore nearest the wharf
wx, wy = px(-122.022, 36.962); i = np.hypot(X-wx, Y-wy).argmin(); CX, CY = round(float(X[i])), round(float(Y[i]))
print('Santa Cruz', CX, CY, 'from', wx, wy)
svg = f'''<!-- Monterey Bay as a nautical chart, for the home page. The shoreline is real (GSHHG full resolution);
     the depth contours are stylised, not soundings. Made by _tools/chart/bay.py. Colors are set in style.css. -->
<svg class="bay-chart" viewBox="540 0 900 640" preserveAspectRatio="xMaxYMin slice" role="img" aria-label="Chart of Monterey Bay, marking Santa Cruz and Moss Landing, with the submarine canyon running out from Moss Landing" focusable="false">
<path class="sea-shoal" d="M530 -10H1450V650H530Z"></path>
<path class="sea-mid" d="{fill(35, 99999)}"></path><path class="sea-deep" d="{fill(100, 99999)}"></path>
<g class="contours">'''+''.join(f'<path{" class=" + chr(34) + "index" + chr(34) if v in (50, 100, 200, 340) else ""} d="{lines(v)}"></path>' for v in L)+f'''</g>
<path class="land" d="{shore}"></path>
<text class="sea-name bay-name" x="1012" y="196">Monterey Bay</text>
<text class="sea-name canyon-name" transform="translate(776 474) rotate(-16)">Monterey Canyon</text>
<circle class="mark-ring" cx="{CX}" cy="{CY}" r="14"></circle><circle class="mark-dot" cx="{CX}" cy="{CY}" r="4.5"></circle>
<text class="place" x="{CX}" y="{CY-23}" text-anchor="middle">Santa Cruz</text>
<circle class="mark-ring" cx="{X0}" cy="{Y0}" r="14"></circle><circle class="mark-dot" cx="{X0}" cy="{Y0}" r="4.5"></circle>
<text class="place" x="{X0+24}" y="{Y0-3}">Moss</text><text class="place" x="{X0+24}" y="{Y0+17}">Landing</text>
</svg>
'''
open(OUT, 'w').write(svg); print(len(svg))
