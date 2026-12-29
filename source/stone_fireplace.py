"""Lays the fireplace stone by stone, the way a mason would. Imported by build.py. Sizes are in metres."""
import math, random
from mathutils import Matrix, Vector
NAME = 'Stone fireplace'
from live import Live, control, frame, least, number


WIDE, HIGH, DEEP = 1.70, 2.40, .50     # the whole chimney breast. It stands against a wall at Y = 0, and faces the room, towards -Y
OPEN_W, OPEN_H = .94, .84              # the opening for the fire
BACK = .12                             # how thick the stones at the back of the fire are
BEAM = (1.34, .20, .20)                # the oak beam over the opening
HEARTH = (1.70, .44, .035)             # the stones in front: width, how far they come out, and how high they stand
T = .155                               # how far each stone goes into the wall
JOINT, SEED = .008, 6                  # the gap between stones, and a different arrangement for each number
BEDS = (.085, .165)                    # the thinnest and thickest courses
ATTIC = .35                            # how much further the chimney goes, up through a ceiling
MORTAR = control('Mortar depth', 'M', .019, 0., .045, tip='How far the mortar sits behind the face of the stones. 0 is filled flush')   # a setting in Blender too. The rest need a rebuild
MOVING = []
MATERIALS = {'limestone/Limestone': ['Limestone'], 'lime-mortar/Lime mortar': ['Lime mortar'], 'wood-oak/Oak wood': ['Oak', 'Oak end grain']}
GROUPS = {'wooden-board/Wooden board': ['Wooden board'], 'limestone-block/Limestone block': ['Limestone block']}


def own_groups(): return mortar_block(), smoke()


def mortar_block():
    """Mortar block: a rough block of mortar for the stones to sit in."""
    import bpy
    g = bpy.data.node_groups.new('Mortar block', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N, L = g.nodes.new, g.links.new; I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    for n, d in (('Length', 1.), ('Width', .4), ('Height', .5), ('Unevenness', .5), ('Soot', 0.)): s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = d; s.min_value = 0.
    s = I.new_socket('Soot middle', in_out='INPUT', socket_type='NodeSocketVector'); s.description = 'Where the smoke is, measured from the middle of the block'; I.new_socket('Mortar', in_out='INPUT', socket_type='NodeSocketMaterial'); menu = I.new_socket('Detail', in_out='INPUT', socket_type='NodeSocketMenu'); i = N('NodeGroupInput').outputs
    def m(op, a, b=0., c=0.): q = N('ShaderNodeMath'); q.operation = op; [L(v, q.inputs[k]) if hasattr(v, 'links') else setattr(q.inputs[k], 'default_value', v) for k, v in enumerate((a, b, c))]; return q.outputs[0]
    w = N('GeometryNodeMenuSwitch'); w.data_type = 'FLOAT'; w.enum_items.clear(); L(i['Detail'], w.inputs[0])
    for n, v in (('Hero', .006), ('Standard', .030), ('Background', .30)): w.enum_items.new(n); w.inputs[n].default_value = v
    size = N('ShaderNodeCombineXYZ'); [L(i[n], size.inputs[k]) for k, n in enumerate(('Length', 'Width', 'Height'))]; c = N('GeometryNodeMeshCube'); L(size.outputs[0], c.inputs[0]); [L(m('MAXIMUM', m('ROUND', m('DIVIDE', i[n], w.outputs[0])), 2.), c.inputs[k + 1]) for k, n in enumerate(('Length', 'Width', 'Height'))]
    P = N('GeometryNodeInputPosition').outputs[0]; h = 0.
    for f, a in ((7., .016), (31., .005), (120., .0014)): t = N('ShaderNodeTexNoise'); L(P, t.inputs['Vector']); t.inputs['Scale'].default_value = f; t.inputs['Detail'].default_value = 3.; h = m('ADD', h, m('MULTIPLY', m('SUBTRACT', t.outputs[0], .5), a * 2.))
    v = N('ShaderNodeVectorMath'); v.operation = 'SCALE'; L(N('GeometryNodeInputNormal').outputs[0], v.inputs[0]); L(m('MULTIPLY', h, m('MULTIPLY', i['Unevenness'], 2.)), v.inputs['Scale']); far = N('ShaderNodeVectorMath'); far.operation = 'DISTANCE'; L(P, far.inputs[0]); L(i['Soot middle'], far.inputs[1]); soot = m('MULTIPLY', m('MINIMUM', m('MAXIMUM', m('SUBTRACT', 1.65, m('DIVIDE', far.outputs['Value'], .42)), 0.), 1.), i['Soot'])
    n = N('GeometryNodeInputNormal').outputs[0]; ab = N('ShaderNodeVectorMath'); ab.operation = 'ABSOLUTE'; cap = N('GeometryNodeCaptureAttribute'); cap.capture_items.new('VECTOR', 'uv'); cap.domain = 'CORNER'; L(c.outputs[0], cap.inputs[0]); sn = N('ShaderNodeSeparateXYZ'); fn = N('GeometryNodeFieldOnDomain'); fn.data_type = 'FLOAT_VECTOR'; fn.domain = 'FACE'; L(n, next(s for s in fn.inputs if s.enabled)); L(next(s for s in fn.outputs if s.enabled), ab.inputs[0]); L(ab.outputs[0], sn.inputs[0]); sp = N('ShaderNodeSeparateXYZ'); L(P, sp.inputs[0])
    isx, isz = m('GREATER_THAN', sn.outputs[0], .6), m('GREATER_THAN', sn.outputs[2], .6); uv = N('ShaderNodeCombineXYZ'); L(m('ADD', sp.outputs[0], m('MULTIPLY', isx, m('SUBTRACT', sp.outputs[1], sp.outputs[0]))), uv.inputs[0]); L(m('ADD', sp.outputs[2], m('MULTIPLY', isz, m('SUBTRACT', sp.outputs[1], sp.outputs[2]))), uv.inputs[1]); L(uv.outputs[0], cap.inputs['uv']); mv = N('GeometryNodeSetPosition'); L(cap.outputs[0], mv.inputs['Geometry']); L(v.outputs[0], mv.inputs['Offset']); geo = mv.outputs[0]
    for name, val, kind, dom in (('UVMap', cap.outputs['uv'], 'FLOAT2', 'CORNER'), ('soot', soot, 'FLOAT', 'POINT')): st = N('GeometryNodeStoreNamedAttribute'); st.data_type = kind; st.domain = dom; st.inputs['Name'].default_value = name; L(geo, st.inputs['Geometry']); L(val, next(s for s in st.inputs if s.name == 'Value' and s.enabled)); geo = st.outputs[0]
    sm = N('GeometryNodeSetMaterial'); L(geo, sm.inputs[0]); L(i['Mortar'], sm.inputs['Material']); L(sm.outputs[0], N('NodeGroupOutput').inputs[0]); menu.default_value = 'Hero'; return g


def smoke():
    """Smoke: stains everything by where it stands in the fireplace, so the soot runs across stones and joints alike."""
    import bpy
    g = bpy.data.node_groups.new('Smoke', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N, L = g.nodes.new, g.links.new; I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); I.new_socket('Fireplace', in_out='INPUT', socket_type='NodeSocketObject'); s = I.new_socket('Smoke', in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = 1.; s.min_value = 0.; s.max_value = 1.; s.subtype = 'FACTOR'; i = N('NodeGroupInput').outputs
    def m(op, a, b=0.): q = N('ShaderNodeMath'); q.operation = op; [L(v, q.inputs[k]) if hasattr(v, 'links') else setattr(q.inputs[k], 'default_value', v) for k, v in enumerate((a, b))]; return q.outputs[0]
    add = lambda a, *r: add(m('ADD', a, r[0]), *r[1:]) if r else a; mul = lambda a, *r: mul(m('MULTIPLY', a, r[0]), *r[1:]) if r else a; sub = lambda a, b: m('SUBTRACT', a, b); cl = lambda v: m('MINIMUM', m('MAXIMUM', v, 0.), 1.); bell = lambda v, w: m('EXPONENT', mul(m('POWER', m('DIVIDE', v, w), 2.), -1.))
    def ease(v, a, b): t = cl(m('DIVIDE', sub(v, a), b - a)); return mul(t, t, sub(3., mul(t, 2.)))
    o = N('GeometryNodeObjectInfo'); o.transform_space = 'RELATIVE'; L(i['Fireplace'], o.inputs['Object']); inv = N('FunctionNodeInvertMatrix'); L(o.outputs['Transform'], inv.inputs[0]); tp = N('FunctionNodeTransformPoint'); L(N('GeometryNodeInputPosition').outputs[0], tp.inputs[0]); L(inv.outputs[0], tp.inputs[1]); P = tp.outputs[0]; sp = N('ShaderNodeSeparateXYZ'); L(P, sp.inputs[0]); x, y, z = sp.outputs[:3]
    def noise(scale, detail, at=(0., 0., 0.)): mp = N('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY_ADD'; L(P, mp.inputs[0]); mp.inputs[1].default_value = scale; mp.inputs[2].default_value = at; t = N('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.; t.inputs['Detail'].default_value = detail; t.inputs['Roughness'].default_value = .62; L(mp.outputs[0], t.inputs['Vector']); return sub(t.outputs[0], .5)
    drift = noise((4.2, 4.2, 2.4), 3.); lick = noise((13., 13., 3.2), 5., (5., 2., 9.)); fleck = noise((60., 60., 45.), 4., (1., 7., 3.))
    half = OPEN_W / 2; within = sub(1., ease(m('ABSOLUTE', x), half + .02, half + .10)); under = sub(1., ease(z, OPEN_H + .16, OPEN_H + .24)); indoors = ease(add(y, mul(drift, .16)), -DEEP - .01, -DEEP + .30)   # none at the front, thickest at the back
    rise = add(.62, mul(ease(z, .10, .62), .46)); burnt = mul(bell(x, .27), bell(sub(z, .13), .17), ease(y, -.30, -.16), .62)   # low on the back wall the fire is hot enough to burn the soot off again
    inside = mul(within, under, indoors, sub(rise, burnt)); floor = mul(sub(1., ease(z, .045, .07)), bell(x, .40), ease(add(y, mul(drift, .22)), -DEEP - .24, -DEEP + .16), .78); inside = m('MAXIMUM', mul(inside, ease(z, .035, .075)), floor)
    spill = mul(sub(1., ease(m('ABSOLUTE', add(x, mul(drift, .30))), .16, half + .12)), sub(1., ease(add(z, mul(lick, .5)), OPEN_H + .02, OPEN_H + .62)), ease(z, OPEN_H - .16, OPEN_H), sub(1., ease(y, -DEEP + .02, -DEEP + .06)), .40)   # smoke that rolled out from under the beam
    lip = mul(sub(1., ease(y, -DEEP + .0, -DEEP + .16)), within, ease(z, .25, OPEN_H), under, .30); soot = m('MAXIMUM', m('MAXIMUM', inside, spill), lip); soot = cl(mul(soot, add(1., mul(drift, .55), mul(lick, .85), mul(fleck, .40)), i['Smoke'])); geo = i['Geometry']
    for name in ('soot', 'grime'): st = N('GeometryNodeStoreNamedAttribute'); st.data_type = 'FLOAT'; st.domain = 'POINT'; st.inputs['Name'].default_value = name; L(geo, st.inputs['Geometry']); L(soot if name == 'soot' else mul(soot, .9), next(s for s in st.inputs if s.name == 'Value' and s.enabled)); geo = st.outputs[0]
    L(geo, N('NodeGroupOutput').inputs[0]); return g


def pieces():
    R = random.Random(SEED); out = []; below = {}; fixed = (0., OPEN_H, OPEN_H + BEAM[2], HIGH, HIGH + ATTIC); w, o = WIDE / 2, OPEN_W / 2; top = OPEN_H + BEAM[2]; UP = Vector((0, 0, 1)); STAIN = [('Smoke', dict(Fireplace='ASSEMBLY'))]; F, L, RT = Vector((0, -1, 0)), Vector((-1, 0, 0)), Vector((1, 0, 0))
    def bed(z, p): return z if min(abs(z - f) for f in fixed) < 1e-6 else z + .0035 * math.sin(p.x * 6.1 + z * 31) + .0030 * math.sin(p.y * 8.3 + z * 47)   # beds are never quite level, and both courses follow the same line
    def courses(a, b):   # the rock came out of the ground in beds of different thickness
        n = max(1, round((b - a) / (sum(BEDS) / 2))); v = [R.uniform(*BEDS) for _ in range(n)]; t = sum(v); e = [a]; [e.append(e[-1] + (b - a) * q / t) for q in v]; e[-1] = b; return e
    def block(quad, z0, z1, line, outward, corner=False):   # `quad` is where the two ends sit, at the bottom and at the top. The neighbour uses the same line
        (a0, a1), (b0, b1) = quad; side = (-outward).cross(UP); g = JOINT / 2; at = lambda u: line + side * u; P = [(a0 + g, bed(z0, at(a0)) + g), (b0 - g, bed(z0, at(b0)) + g), (a1 + g, bed(z1, at(a1)) - g), (b1 - g, bed(z1, at(b1)) - g)]
        l, h = (P[1][0] + P[3][0] - P[0][0] - P[2][0]) / 2, (P[2][1] + P[3][1] - P[0][1] - P[1][1]) / 2; u, z = sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4; fit = [(p[0] - u - sx * l / 2, 0., p[1] - z - sz * h / 2) for p, (sx, sz) in zip(P, ((-1, -1), (1, -1), (-1, 1), (1, 1)))]; mid = at(u) - outward * T / 2 + outward * R.uniform(-.003, .004); mid.z = z
        out.append(dict(name=f'stone {len(out) + 1}', group='Limestone block', set=dict(Length=l, Depth=T, Height=h, Bottom_left=fit[0], Bottom_right=fit[1], Top_left=fit[2], Top_right=fit[3], Out_of_square=.03, Broken_corners=.07, Edge_chips=.45, Split_faces=.62, Layers=.28, Fossils=0., Hero_spacing=.0021, Depth_spacing=1.5 if corner else 4., Seed=len(out) + 1), mat={'Limestone': 'Limestone'}, at=frame(side, -outward, mid), then=STAIN))
    def lay(face, a, b, zs, j, line, outward, ends=(False, False), taken=()):   # one course, from a to b along the wall. `taken` is where a tall stone already stands
        old = below.get(face, []); z0, z1 = zs[j], zs[j + 1]; new = []; runs = []; u = a
        for s, e in sorted(taken): runs.append((u, s)); u = e; new += [s, e]
        runs.append((u, b)); tall = []
        for s, e in runs:
            if e - s < .03: continue
            best = None; short, want = .10, .27
            for _ in range(300):   # like a mason, try stones until every joint sits well clear of the joints below
                n = max(1, round((e - s) / want + R.uniform(-.8, .8))); v = [R.uniform(.55, 1.6) for _ in range(n)]; t = sum(v); c = [s]; [c.append(c[-1] + (e - s) * q / t) for q in v]; clear = min([abs(q - k) for q in c[1:-1] for k in old] + [.09]); thin = min(q - p for p, q in zip(c, c[1:])); long = max(q - p for p, q in zip(c, c[1:])); score = clear * 3 + min(thin, short) * 2 - max(0, long - .46) * 3
                if best is None or score > best[0]: best = (score, c)
            c = best[1]; c[-1] = e; tilt = [0.] + [max(-.013, min(.013, R.gauss(0, .006))) for _ in c[1:-1]] + [0.]; new += c[1:-1]; done = False; tops = {}
            for i, (p, q) in enumerate(zip(c, c[1:])):
                up = z1
                if not done and 0 < i < len(c) - 2 and j + 2 < len(zs) and q - p < .30 and z1 - z0 < .13 and zs[j + 2] - z0 < .27 and R.random() < .45: up = zs[j + 2]; tilt[i] = tilt[i + 1] = 0.; done = True; tall.append((p, q))   # now and then a stone runs up through two courses
                tops[i] = up
            for i, (p, q) in enumerate(zip(c, c[1:])): block(((p - tilt[i], p + tilt[i]), (q - tilt[i + 1], q + tilt[i + 1])), z0, tops[i], line, outward, (i == 0 and ends[0]) or (i == len(c) - 2 and ends[1]))
        below[face] = new; return tall
    def mortar(name, lo, hi): size = [b - a for a, b in zip(lo, hi)]; out.append(dict(name=name, group='Mortar block', set=dict(Length=size[0], Width=size[1], Height=size[2], Unevenness=.35), mat={'Mortar': 'Lime mortar'}, at=frame((1, 0, 0), (0, 1, 0), [(a + b) / 2 for a, b in zip(lo, hi)]), then=STAIN))
    i = MORTAR
    front = Vector((0, -DEEP, 0))
    def chimney(z0, z1):
        zs = courses(z0, z1); ts = {}
        for j in range(len(zs) - 1):
            turn = j % 2 == 0; k = 0. if turn else T; ts['f'] = lay('front', -w + k, w - k, zs, j, front, F, (True, True), ts.get('f', ()))
            for s, n, d in ((-1, 'left', L), (1, 'right', RT)): near = -DEEP + (T if turn else 0.); A, B = sorted((s * near, 0.)); ts[n] = lay(f'{n} outer', A, B, zs, j, Vector((s * w, 0, 0)), d, (s > 0, s < 0), ts.get(n, ()))
    # the two sides of the fire. At each corner, the front stone and the side stone take turns to run through, so the corner is locked together
    z = courses(0, OPEN_H); above = [OPEN_H, OPEN_H + BEAM[2] * .46, top]
    for s, n in ((-1, 'left'), (1, 'right')):
        x0, x1 = sorted((s * w, s * o)); mortar(f'{n} mortar', (x0 + i, -DEEP + i, 0), (x1 - i, 0, top)); outer, inner = (RT, L) if s > 0 else (L, RT); tall = {}
        for zs, key in ((z, 'low'), (above, 'beam')):
            for j in range(len(zs) - 1):
                turn = j % 2 == 0; a, b = (x0, x1) if key == 'low' else sorted((s * w, s * BEAM[0] / 2)); cut_out, cut_in = (0 if turn else T), (T if turn and key == 'low' else 0); lo, hi = (a + cut_in, b - cut_out) if s > 0 else (a + cut_out, b - cut_in); lay(f'{n} front', lo, hi, zs[j:j + 2], 0, front, F, (True, True))
                y = lambda u: (-u if s < 0 else u); far, near = 0., -DEEP + (T if turn else 0.); A, B = sorted((y(near), y(far))); tall['o'] = lay(f'{n} outer', A, B, zs, j, Vector((s * w, 0, 0)), outer, (s > 0, s < 0), tall.get('o', ()) if j else ())
                if key == 'low': near = -DEEP + (0. if turn else T); y2 = lambda u: (u if s < 0 else -u); A, B = sorted((y2(near), y2(-BACK))); tall['i'] = lay(f'{n} inner', A, B, zs, j, Vector((s * o, 0, 0)), inner, (s < 0, s > 0), tall.get('i', ()) if j else ())
    mortar('back mortar', (-o - .05, -BACK + i, 0), (o + .05, .03, top)); zs = courses(0, top); tall = ()
    for j in range(len(zs) - 1): tall = lay('back', -o, o, zs, j, Vector((0, -BACK, 0)), F, taken=tall)
    out.append(dict(name='beam', group='Wooden board', set=dict(Length=BEAM[0], Width=BEAM[1], Thickness=BEAM[2] - .006, Adze_marks=.9, Tool_marks=0., Edge_radius=.007, Edge_wear=.6, Knocks=.4, Cracks=.7, Warp=.1, Seed=14), mat={'Wood': 'Oak', 'End grain': 'Oak end grain'}, at=frame((1, 0, 0), (0, 1, 0), (0, -DEEP + BEAM[1] / 2 - .012, OPEN_H + BEAM[2] / 2)), then=STAIN))
    mortar('chimney mortar', (-w + i, -DEEP + i, top - .003), (w - i, 0, HIGH + ATTIC)); mortar('throat mortar', (-o - .02, -DEEP + BEAM[1] + .01, OPEN_H + .06), (o + .02, -BACK + i + .01, top)); chimney(top, HIGH)
    # the hearth: big slabs, let into the floor, laid on their natural beds
    hw, hd, hz = HEARTH; mortar('hearth mortar', (-hw / 2 + .01, -DEEP - hd + .012, -.09), (hw / 2 - .01, -.02, hz - .010)); old = []; rows = [(-DEEP - hd, -DEEP - hd * .47), (-DEEP - hd * .47, -DEEP + .015), (-DEEP + .015, -BACK + .02)]
    for r, (y0, y1) in enumerate(rows):
        edge = hw / 2 if r < 2 else o + .01; best = None
        for _ in range(200): n = round(2 * edge / .50 + R.uniform(-.6, .6)); v = [R.uniform(.7, 1.4) for _ in range(max(2, n))]; t = sum(v); c = [-edge]; [c.append(c[-1] + 2 * edge * q / t) for q in v]; sc = min([abs(q - k) for q in c[1:-1] for k in old] + [.15]); best = (sc, c) if best is None or sc > best[0] else best
        c = best[1]; old = c[1:-1]; lean = [0.] + [R.uniform(-.012, .012) for _ in old] + [0.]
        for k, (a, b) in enumerate(zip(c, c[1:])): out.append(dict(name=f'hearth stone {len(out) + 1}', group='Limestone block', set=dict(Length=b - a - JOINT, Depth=y1 - y0 - JOINT, Height=.07, Out_of_square=0., Broken_corners=.10, Split_faces=.4, Edge_chips=.55, Layers=.4, Bed_roughness=.4, Fossils=.4, Hero_spacing=.0016, Seed=300 + len(out)), mat={'Limestone': 'Limestone'}, at=frame((1, 0, 0), (0, 1, 0), ((a + b) / 2, (y0 + y1) / 2, hz - .035 + R.uniform(-.002, .002))), then=STAIN))
    chimney(HIGH, HIGH + ATTIC); return out
