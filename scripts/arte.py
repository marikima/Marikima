# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools==4.60.1"]
# ///
"""Genera todo el arte animado del perfil.

Desde la raíz del repositorio:
  uv run scripts/arte.py perfil
      Banner, cubos de datos/proyectos.json, iconos, agentes y botones.
  uv run scripts/arte.py portada "mi-proyecto" "Qué problema resuelve" construccion java,postgres salida.svg
      Portada de un repositorio. Estados: idea | construccion | lista.
      Los iconos disponibles están en datos/iconos.json.

El texto se convierte en trazos porque GitHub no carga fuentes externas en un SVG.
"""
import base64
import json
import math
import random
import sys
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

RAIZ = Path(__file__).resolve().parent.parent
NEGRO, NOCHE, MORADO, VIOLETA = "#08060c", "#1a0c2c", "#7d3cf0", "#c4a2ff"
ROJO, SANGRE, BLANCO, SAKURA = "#ff2440", "#7d0a1c", "#f6f1fa", "#ff7eb0"
FUENTES = {n: TTFont(RAIZ / f"assets/fuentes/ChakraPetch-{n}.ttf") for n in ("Bold", "Medium")}
FUENTES["JP"] = TTFont(RAIZ / "assets/fuentes/DelaGothicOne-parcial.ttf")
ICONOS = json.loads((RAIZ / "datos/iconos.json").read_text(encoding="utf-8"))
PROYECTOS = json.loads((RAIZ / "datos/proyectos.json").read_text(encoding="utf-8"))

CUERVO = ("M0,50C14,40 26,35 38,33C44,17 62,11 78,17C95,23 105,38 118,50C142,61 170,82 197,112"
          "L238,147L222,147L240,161L200,153C176,147 160,141 146,135C130,147 108,149 92,141"
          "C66,129 49,105 46,79C45,69 42,61 38,57C26,57 12,55 0,50Z")
VUELO = ("M-54,-14C-34,-22 -14,-14 0,2C14,-14 34,-22 54,-14C36,-11 19,-2 8,9"
         "L0,17L-8,9C-19,-2 -36,-11 -54,-14Z")

ESTILO = """
.g{animation:g 14s linear infinite}.gi{animation:g 22s linear infinite reverse}@keyframes g{to{transform:rotate(360deg)}}
.o{transform-box:fill-box;transform-origin:center}
.ll{animation:ll 1.1s linear infinite}@keyframes ll{to{transform:translate(-90px,600px)}}
.t{animation:t 4s steps(5) infinite alternate}@keyframes t{to{opacity:.3}}
.n{animation:n 6s linear infinite}@keyframes n{0%,41%,44%,47%,100%{opacity:1}42%,43%,46%{opacity:.25}}
.r{animation:r 4.5s steps(1) infinite}@keyframes r{0%,100%{transform:translate(-4px,2px)}62%{transform:translate(-13px,0)}65%{transform:translate(9px,3px)}68%{transform:translate(-20px,-2px)}71%{transform:translate(-4px,2px)}}
.m{animation:m 4.5s steps(1) infinite}@keyframes m{0%,100%{transform:translate(4px,-2px)}62%{transform:translate(15px,1px)}65%{transform:translate(-8px,-3px)}68%{transform:translate(22px,2px)}71%{transform:translate(4px,-2px)}}
.e1{animation:e1 5s ease-in-out infinite}@keyframes e1{0%,55%,100%{transform:translate(0,0)}68%,80%{transform:translate(-86px,0)}}
.e2{animation:e2 5s ease-in-out infinite}@keyframes e2{0%,55%,100%{transform:translate(0,0)}68%,80%{transform:translate(-44px,0)}}
.ca{animation:ca 7s linear infinite}@keyframes ca{to{transform:translate(1500px,-40px)}}
.cb{animation:cb 9s linear infinite}@keyframes cb{to{transform:translate(-1500px,30px)}}
.k1{animation:k1 15s linear infinite}@keyframes k1{to{transform:translate(480px,-80px)}}
.k2{animation:k2 15s linear infinite}@keyframes k2{to{transform:translate(-480px,80px)}}
.fa{animation:fa 3.2s ease-in-out infinite alternate}@keyframes fa{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
.pe{animation:pe 11s linear infinite}@keyframes pe{to{transform:translate(-420px,760px) rotate(560deg)}}
.pata{animation:pata .9s ease-in-out infinite alternate}@keyframes pata{from{transform:rotate(-14deg)}to{transform:rotate(16deg)}}
.ba{animation:ba 6s linear infinite}@keyframes ba{from{transform:translateY(-60px)}to{transform:translateY(720px)}}
.cu{animation:cu 1.1s steps(1) infinite}@keyframes cu{50%{opacity:0}}
.v{animation:v 11s linear infinite}@keyframes v{to{transform:translate(-1500px,-120px)}}
.a{animation:a .5s ease-in-out infinite alternate}@keyframes a{to{transform:scaleY(.35)}}
.ojo{animation:ojo 3s ease-in-out infinite alternate}@keyframes ojo{to{opacity:.35}}
.b{animation:b 3.4s ease-in-out infinite alternate}@keyframes b{to{transform:translateY(-12px)}}
.d{stroke-dasharray:90 1200;animation:d 5s linear infinite}@keyframes d{from{stroke-dashoffset:1290}to{stroke-dashoffset:0}}
.p{stroke-dasharray:14 400;animation:p 3s linear infinite}@keyframes p{from{stroke-dashoffset:414}to{stroke-dashoffset:0}}
.s{animation:s 5s linear infinite}@keyframes s{to{transform:translateY(300px)}}
.q1{animation:q1 4.2s linear infinite}@keyframes q1{0%{transform:none;opacity:0}6%,92%{opacity:1}100%{transform:translateX(420px);opacity:0}}
.q2{animation:q2 4.2s ease-in infinite}@keyframes q2{0%{transform:none;opacity:0}6%{opacity:1}34%{transform:translateX(126px);opacity:1}48%,100%{transform:translate(70px,92px);opacity:0}}
.f1{transform-box:fill-box;transform-origin:left;animation:f1 6s ease-in-out infinite}@keyframes f1{0%{transform:scaleX(0)}22%,86%{transform:none}100%{transform:scaleX(0)}}
.f2{animation:f2 6s ease-in-out infinite}@keyframes f2{0%,100%{transform:translate(300px,150px)}22%{transform:translate(120px,40px)}45%{transform:translate(330px,80px)}66%{transform:translate(110px,140px)}}
.at{animation:at 3s ease-in infinite}@keyframes at{0%{transform:translateX(230px);opacity:0}15%{opacity:1}80%{transform:translateX(96px);opacity:1}92%,100%{transform:translateX(112px) scale(2.4);opacity:0}}
.fl{animation:fl 1.1s ease-in-out infinite alternate}@keyframes fl{to{transform:translateY(9px)}}
.cr{animation:cr 9s linear infinite}@keyframes cr{0%{transform:none;opacity:0}8%,92%{opacity:1}100%{transform:translate(330px,-26px);opacity:0}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}"""


# ---------- texto ----------
def trazos(texto, x, y, tam, peso="Bold", ancla="i"):
    """Devuelve (path, ancho). ancla: i = inicio, m = medio."""
    f = FUENTES[peso]
    glifos, cmap = f.getGlyphSet(), f.getBestCmap()
    esc = tam / f["head"].unitsPerEm
    ancho = sum(glifos[cmap.get(ord(c), ".notdef")].width for c in texto) * esc
    if ancla == "m":
        x -= ancho / 2
    pen = SVGPathPen(glifos, ntos=lambda v: f"{v:.1f}")
    for c in texto:
        g = glifos[cmap.get(ord(c), ".notdef")]
        g.draw(TransformPen(pen, (esc, 0, 0, -esc, x, y)))
        x += g.width * esc
    return pen.getCommands(), ancho


def txt(texto, x, y, tam, color=BLANCO, peso="Medium", ancla="i", extra=""):
    return f'<path d="{trazos(texto, x, y, tam, peso, ancla)[0]}" fill="{color}" {extra}/>'


def ajustar(texto, ancho, tam, peso="Bold"):
    return min(tam, tam * ancho / max(trazos(texto, 0, 0, tam, peso)[1], 1))


def partir(texto, ancho, tam, peso="Medium"):
    lineas, actual = [], ""
    for p in texto.split():
        prueba = f"{actual} {p}".strip()
        if actual and trazos(prueba, 0, 0, tam, peso)[1] > ancho:
            lineas.append(actual)
            actual = p
        else:
            actual = prueba
    return lineas + [actual]


def glitch(d):
    """Título con canales rojo y morado que saltan cada pocos segundos."""
    return (f'<path class="r" transform="translate(-4 2)" d="{d}" fill="{ROJO}"/><path class="m" transform="translate(4 -2)" d="{d}" fill="{MORADO}"/>'
            f'<path d="{d}" fill="{BLANCO}"/>')


# ---------- piezas ----------
def lienzo(w, h, nombre, cuerpo, medidas=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {medidas} role="img" aria-label="{escape(nombre)}">'
            f'<title>{escape(nombre)}</title><defs>'
            f'<linearGradient id="cielo" x2="0" y2="1"><stop stop-color="{NEGRO}"/><stop offset=".55" stop-color="#210b38"/>'
            f'<stop offset="1" stop-color="#6a0f3c"/></linearGradient>'
            f'<linearGradient id="luna" x2=".4" y2="1"><stop stop-color="#ff4a5c"/><stop offset="1" stop-color="#a80e25"/></linearGradient>'
            f'<linearGradient id="piso" x2="0" y2="1"><stop stop-color="{NEGRO}" stop-opacity="0"/><stop offset="1" stop-color="{NEGRO}"/></linearGradient>'
            f'</defs><style>{ESTILO}</style>{cuerpo}</svg>\n')


def icono(clave, x, y, tam, color=None):
    i = ICONOS[clave]
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({tam/24:.3f})" d="{i["path"]}" fill="{color or i["color"]}"/>'


def cuervo(x, y, k, borde=VIOLETA):
    """Cuervo con implantes: circuito en el ala y ojo rojo."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M100,138L97,172M118,140L116,172M85,174L105,172M104,174L126,172" stroke="{NEGRO}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="{CUERVO}" fill="{NEGRO}" stroke="{borde}" stroke-width="3"/>'
            f'<path d="M84,58C112,66 152,94 196,130C156,130 112,122 94,96C87,84 84,70 84,58Z" fill="#241038"/>'
            f'<path d="M94,70L120,84H140L172,112M98,88L118,100H138L156,116" stroke="{ROJO}" stroke-width="2.5" fill="none"/>'
            f'<circle cx="94" cy="70" r="4" fill="{ROJO}"/><circle cx="98" cy="88" r="4" fill="{ROJO}"/>'
            f'<circle cx="58" cy="32" r="11" fill="{ROJO}" opacity=".35" class="ojo"/><circle cx="58" cy="32" r="5.5" fill="{ROJO}"/></g>')


def luna(cx, cy, r, estado="lista"):
    def aro(k, trazo, ancho, guion, clase, color=MORADO):
        return (f'<g transform="translate({cx} {cy})"><circle class="{clase}" r="{r*k:.0f}" fill="none" stroke="{color}" '
                f'stroke-width="{ancho}" stroke-opacity="{trazo}" stroke-dasharray="{guion}"/></g>')
    s = [aro(1.13, .9, 3, f"{r*.9:.0f} {r*.25:.0f}", "g"), aro(1.25, .55, 9, f"3 {r*.09:.0f}", "gi"),
         aro(1.42, .5, 2, f"{r*2:.0f} {r*.5:.0f}", "gi", ROJO), aro(1.62, .35, 2, f"{r*.12:.0f} {r*.12:.0f}", "g")]
    disco = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#luna)"/>' + "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r*k:.0f}" fill="none" stroke="{SANGRE}" stroke-width="{r*.03:.1f}"/>' for k in (.82, .62, .42, .22))
    if estado == "lista":
        return "".join(s) + disco
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{NEGRO}" stroke="{ROJO}" stroke-width="3"/>')
    if estado == "construccion":
        s.append(f'<clipPath id="media"><rect x="{cx}" y="{cy-r}" width="{r}" height="{2*r}"/></clipPath><g clip-path="url(#media)">{disco}</g>')
    return "".join(s)


def torres(rnd, w, base, alto_min, alto_max, color, ventanas, ancho=(46, 104), evitar=None):
    """Una fila de edificios. evitar=(x0, x1, tope) baja los que tapan esa zona."""
    s, luces, x = [], [[], []], -20
    while x < w:
        a = rnd.randint(*ancho)
        h = rnd.randint(alto_min, alto_max)
        if evitar and x + a > evitar[0] and x < evitar[1]:
            h = min(h, evitar[2])
        y = base - h
        forma = rnd.randrange(3)
        s.append(f'<path d="M{x},{base}V{y}' + (f'L{x+a},{y-18}' if forma == 0 else f'H{x+a*.3:.0f}V{y-14}H{x+a*.75:.0f}V{y}H{x+a}' if forma == 1 else f'H{x+a}') + f'V{base}Z"/>')
        if forma == 2:
            s.append(f'<path d="M{x+a//2-1},{y}v-34h3v34z"/>')
            luces[0].append(f'<circle cx="{x+a//2}" cy="{y-36}" r="3" fill="{ROJO}"/>')
        for fila in range(int(y) + 14, int(base), 15):
            for col in range(x + 9, x + a - 9, 13):
                if rnd.random() < ventanas:
                    c = rnd.choices((VIOLETA, ROJO, BLANCO, MORADO), (4, 2, 2, 4))[0]
                    luces[rnd.randrange(2)].append(f'<path d="M{col},{fila}h6v5h-6z" fill="{c}"/>')
        x += a + rnd.randint(0, 5)
    return f'<g fill="{color}">{"".join(s)}</g><g opacity=".85">{"".join(luces[0])}</g><g class="t">{"".join(luces[1])}</g>'


def letrero(texto, x, y, tam, color, retraso, peso="JP"):
    """Letrero vertical de neón."""
    alto, ancho = len(texto) * tam * 1.02 + 16, tam + 18
    letras = "".join(txt(c, x + ancho / 2, y + 6 + (i + .82) * tam * 1.02, tam, color, peso, "m") for i, c in enumerate(texto))
    return (f'<g class="n" style="animation-delay:-{retraso}s"><rect x="{x}" y="{y}" width="{ancho}" height="{alto:.0f}" rx="4" fill="{NEGRO}" '
            f'stroke="{color}" stroke-width="3"/><rect x="{x-5}" y="{y-5}" width="{ancho+10}" height="{alto+10:.0f}" rx="8" fill="none" stroke="{color}" stroke-opacity=".3" stroke-width="5"/>{letras}</g>')


def lluvia(rnd, w, h, n):
    gotas = "".join(f'<path d="M{x},{y}l-{l*.15:.0f},{l}"/>' for x, y, l in
                    ((rnd.randint(0, w + 100), rnd.randint(-600, h), rnd.randint(16, 40)) for _ in range(n)))
    # El patrón se repite cada 600 px para que el bucle no se note.
    return (f'<g class="ll" stroke="{BLANCO}" stroke-opacity=".32" stroke-width="1.5">{gotas}'
            f'<g transform="translate(90 -600)">{gotas}</g></g>')


def autos():
    s = []
    for y, clase, t, color in ((92, "ca", 0, ROJO), (150, "cb", 3, BLANCO), (212, "ca", 4, VIOLETA), (302, "cb", 6, ROJO), (60, "cb", 1, VIOLETA)):
        x, d = (-160, 1) if clase == "ca" else (1400, -1)
        s.append(f'<g class="{clase}" style="animation-delay:-{t}s"><path d="M{x},{y}h{-90*d}" stroke="{color}" stroke-width="3" stroke-opacity=".45"/>'
                 f'<path d="M{x},{y-5}h{26*d}l{9*d},5l{-9*d},4h{-26*d}z" fill="{NEGRO}" stroke="{color}" stroke-width="2"/></g>')
    return "".join(s)


def cabina(x, y):
    """Cabina con forma de farol japonés y luces de neón."""
    return (f'<g transform="translate({x} {y})"><path d="M0,-3V13M-7,-3H7" stroke="{BLANCO}" stroke-width="2.5"/>'
            f'<path d="M-15,13H15L22,20V41L15,48H-15L-22,41V20Z" fill="{NEGRO}" stroke="{ROJO}" stroke-width="2.5"/>'
            f'<path d="M-16,21H-2V34H-16ZM2,21H16V34H2Z" fill="{VIOLETA}"/><path d="M-19,40H19" stroke="{SAKURA}" stroke-width="3"/>'
            f'<path d="M-10,53H10" stroke="{ROJO}" stroke-width="3" stroke-opacity=".6"/></g>')


def tejado(x, y, w, h, color=ROJO):
    """Tejado de pagoda con puntas levantadas. x es el centro, y el alero."""
    return (f'<path d="M{x-w},{y-8}Q{x-w*.62:.0f},{y-3} {x-w*.42:.0f},{y-h}H{x+w*.42:.0f}Q{x+w*.62:.0f},{y-3} {x+w},{y-8}'
            f'L{x+w*.88:.0f},{y+5}H{x-w*.88:.0f}Z" fill="{NEGRO}" stroke="{color}" stroke-width="2.5"/>')


def pagoda(x, base, k=1, pisos=4, fondo="#1b0a2d"):
    s, y, w = [], base, 74
    for i in range(pisos):
        a = w * .62
        s.append(f'<path d="M{x-a*k:.0f},{y:.0f}V{y-44*k:.0f}H{x+a*k:.0f}V{y:.0f}Z" fill="{fondo}"/>')
        s += [f'<rect class="{"t" if (i+j)%2 else ""}" x="{x+(j-1)*a*.62*k-6*k:.0f}" y="{y-28*k:.0f}" width="{12*k:.0f}" height="{18*k:.0f}" fill="{ROJO if j==1 else SAKURA}"/>' for j in range(3)]
        y -= 42 * k
        s.append(tejado(x, round(y), round(w * k), round(20 * k)))
        y -= 14 * k
        w *= .84
    return "".join(s) + f'<path d="M{x},{y:.0f}V{y-46*k:.0f}M{x-7*k:.0f},{y-14*k:.0f}H{x+7*k:.0f}M{x-5*k:.0f},{y-24*k:.0f}H{x+5*k:.0f}" stroke="{ROJO}" stroke-width="2.5"/>'


def torii(x, base, k=1):
    return (f'<g transform="translate({x} {base}) scale({k})" fill="{NEGRO}" stroke="{ROJO}" stroke-width="3"><path d="M-52,0L-44,-104H-32L-38,0ZM52,0L44,-104H32L38,0Z"/>'
            f'<path d="M-58,-84H58V-74H-58Z"/><path d="M-78,-124Q0,-106 78,-124L72,-104Q0,-92 -72,-104Z"/></g>')


def farol(x, y, k=1, signo="夜", retraso=0):
    return (f'<g transform="translate({x} {y}) scale({k})"><g class="fa" style="animation-delay:-{retraso}s"><path d="M0,0V26" stroke="{VIOLETA}" stroke-width="2"/>'
            f'<ellipse cy="58" rx="38" ry="40" fill="{ROJO}" opacity=".22"/><ellipse cy="58" rx="27" ry="31" fill="#d3142f" stroke="{SAKURA}" stroke-width="2"/>'
            f'<path d="M-14,26H14M-14,90H14" stroke="{NEGRO}" stroke-width="7"/><path d="M0,94V112" stroke="{SAKURA}" stroke-width="3"/>{txt(signo, 0, 70, 30, NEGRO, "JP", "m")}</g></g>')


def flor(x, y, k, color):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({k:.2f})" fill="{color}">' + "".join(
        f'<ellipse cy="-7" rx="5" ry="7.5" transform="rotate({a})"/>' for a in range(0, 360, 72)) + f'<circle r="3" fill="{SANGRE}"/></g>'


def rama(rnd, x, y, espejo=1, k=1):
    """Rama de cerezo que entra desde una esquina."""
    puntos = ((-60, 34), (-105, 58), (-150, 60), (-190, 92), (-232, 96), (-90, 96), (-130, 118), (-40, 78), (-268, 128), (-170, 20), (-215, 38))
    flores = "".join(flor(a + rnd.randint(-13, 13), b + rnd.randint(-13, 13), rnd.uniform(.7, 1.35), rnd.choice((SAKURA, "#ff4d7d", "#ffb3cf")))
                     for a, b in puntos for _ in range(4))
    return (f'<g transform="translate({x} {y}) scale({espejo*k} {k})"><path d="M20,-10C-50,40 -120,40 -190,90S-250,110 -280,136M-60,34C-80,70 -110,100 -140,122M-120,48C-150,40 -180,20 -222,34" '
            f'stroke="#3a0d22" stroke-width="8" fill="none" stroke-linecap="round"/>{flores}</g>')


def petalos(rnd, w, n):
    return "".join(f'<g class="pe" style="animation-delay:-{rnd.uniform(0,11):.1f}s;animation-duration:{rnd.uniform(9,16):.1f}s">'
                   f'<path transform="translate({rnd.randint(120,w+380)} -30) scale({rnd.uniform(.7,1.5):.1f})" d="M0,0C5,-9 14,-7 13,1C11,8 4,8 0,0Z" fill="{rnd.choice((SAKURA,"#ff4d7d"))}"/></g>' for _ in range(n))


def maneki(x, y, k=1):
    """Gato de la suerte en neón: Tito saluda con la pata."""
    n = f'fill="none" stroke="{SAKURA}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-62,-6L-58,-66L-30,-44Q0,-54 30,-44L58,-66L62,-6Q64,26 40,38Q72,70 62,124H-62Q-72,70 -40,38Q-64,26 -62,-6Z" fill="{NEGRO}" stroke="{ROJO}" stroke-opacity=".35" stroke-width="16"/>'
            f'<path d="M-62,-6L-58,-66L-30,-44Q0,-54 30,-44L58,-66L62,-6Q64,26 40,38Q72,70 62,124H-62Q-72,70 -40,38Q-64,26 -62,-6Z" {n}/>'
            f'<path d="M-36,-2Q-26,-14 -16,-2M16,-2Q26,-14 36,-2M-6,12H6L0,18ZM0,18Q-8,28 -15,20M0,18Q8,28 15,20M-46,12L-78,6M-46,20L-76,24M46,12L78,6M46,20L76,24" {n.replace(SAKURA, BLANCO).replace('"5"', '"4"')}/>'
            f'<path d="M-42,42Q0,60 42,42" stroke="{ROJO}" stroke-width="9" fill="none"/><circle cy="58" r="10" fill="#ffd0e0" stroke="{ROJO}" stroke-width="3"/>'
            f'<g transform="translate(56 74)"><g class="pata"><path d="M-8,14C10,-6 14,-40 12,-66A17,17 0 0 1 46,-66C48,-30 36,6 8,30Z" fill="{NEGRO}" {n.replace('fill="none" ', '')}/><path d="M22,-66V-74M34,-66V-74" {n}/></g></g>'
            f'</g>')


def metro(x, y, k=1):
    """Metrocable completo: sale de una estación y llega a la torre. Lienzo propio de 700x260."""
    cabinas = "".join(f'<g class="k1" style="animation-delay:-{d}s">{cabina(110, 146)}</g>' for d in (1.5, 6.5, 11.5))
    vuelta = "".join(f'<g class="k2" style="animation-delay:-{d}s">{cabina(590, 122)}</g>' for d in (4, 11.5))
    rueda = lambda a, b, c: (f'<g transform="translate({a} {b})"><circle r="{c}" fill="{NEGRO}" stroke="{ROJO}" stroke-width="4"/><g class="g" style="animation-duration:5s">'
                             f'<path d="M0,-{c}V{c}M-{c},0H{c}" stroke="{VIOLETA}" stroke-width="3"/><circle r="5" fill="{ROJO}"/></g></g>')
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M80,151L620,61M80,207L620,117" stroke="{BLANCO}" stroke-opacity=".75" stroke-width="2.5"/>'
            f'<path d="M340,260L346,106H358L364,260Z" fill="{NEGRO}" stroke="{MORADO}" stroke-width="2"/><path d="M318,108H386M318,164H386" stroke="{ROJO}" stroke-width="5"/>{vuelta}{cabinas}'
            # Estación de salida
            f'<path d="M22,260V122H146V260Z" fill="#12071f" stroke="{MORADO}" stroke-width="2.5"/>{tejado(84, 122, 92, 30)}'
            f'<path class="t" d="M34,212H134V246H34Z" fill="{MORADO}" opacity=".8"/>{txt("駅", 84, 196, 54, ROJO, "JP", "m", 'class="n"')}'
            # Torre de llegada
            f'<path d="M546,260V66H646V260Z" fill="#12071f" stroke="{MORADO}" stroke-width="2.5"/>{tejado(596, 176, 80, 22, MORADO)}{tejado(596, 66, 84, 30)}'
            + rueda(596, 112, 28) + f'<path class="t" d="M560,196H632V210H560ZM560,220H632V234H560Z" fill="{SAKURA}" opacity=".85"/><path d="M596,36V2" stroke="{ROJO}" stroke-width="3"/><circle class="ojo" cx="596" cy="0" r="6" fill="{ROJO}"/></g>')


def barrido(w, h):
    """Líneas de pantalla y una banda de luz que baja."""
    return (f'<pattern id="lin" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0,0H4" stroke="{NEGRO}" stroke-opacity=".5" stroke-width="2"/></pattern>'
            f'<rect width="{w}" height="{h}" fill="url(#lin)"/><rect class="ba" width="{w}" height="46" fill="{VIOLETA}" opacity=".07"/>')


def bandada():
    s = []
    for x, y, k, t in ((1390, 120, .62, 0), (1440, 165, .48, 0), (1350, 205, .4, .2), (1400, 90, .5, 5.6), (1460, 140, .7, 5.7)):
        estela = "".join(f'<path transform="translate({x+18*i*k*2:.0f} {y+2*i})scale({k})" d="{VUELO}" fill="{c}" opacity="{o}"/>'
                         for i, c, o in ((3, MORADO, .3), (2, ROJO, .45), (1, VIOLETA, .5)))
        s.append(f'<g class="v" style="animation-delay:-{t}s">{estela}<g transform="translate({x} {y}) scale({k})"><path class="a" d="{VUELO}" fill="{NEGRO}" stroke="{VIOLETA}" stroke-width="2"/></g></g>')
    return "".join(s)


def incrustar(ruta):
    return "data:image/webp;base64," + base64.b64encode((RAIZ / ruta).read_bytes()).decode()


# ---------- escenas ----------
def ubicacion(w):
    d, ancho = trazos("Medellín, Colombia", w - 330, 53, 30)
    x0 = w - 384
    return (f'<path d="M{x0+16},18H{w-22}V56L{w-38},72H{x0}V34Z" fill="{NEGRO}" stroke="{ROJO}" stroke-width="3"/><path d="{d}" fill="{BLANCO}"/>'
            f'<g transform="translate({x0+30} 62)"><g class="fl"><path d="M0,0C-6,-9 -11,-14 -11,-21A11,11 0 0 1 11,-21C11,-14 6,-9 0,0Z" fill="{ROJO}"/><circle cy="-21" r="4" fill="{NEGRO}"/></g></g>')


def banner():
    """Portada sin foto: la ciudad japonesa, la luna y el metrocable. El retrato va en la foto de perfil."""
    w, h, rnd = 1280, 680, random.Random(794)
    b = [f'<rect width="{w}" height="{h}" fill="url(#cielo)"/>', luna(960, 262, 216), autos(), bandada(),
         torres(rnd, w, h, 150, 270, "#2c1148", .16), pagoda(960, 650, 1.5, 5), torres(rnd, w, h, 50, 120, "#150a24", .3),
         metro(26, 452, .86), torii(1165, 672, 1.5), letrero("マリキマ", 1226, 330, 34, SAKURA, 1), letrero("安全", 716, 300, 32, ROJO, 4),
         farol(700, 0, 1, "夜", 1), farol(782, 0, .75, "電", 2.2),
         torres(rnd, w, h, 8, 34, NEGRO, .3, (40, 80)), f'<rect y="610" width="{w}" height="70" fill="url(#piso)"/>',
         rama(rnd, 1290, 74, 1, 1.05), petalos(rnd, w, 26), lluvia(rnd, w, h, 60), barrido(w, h), ubicacion(w)]
    for t, y in (("Mariana", 124), ("Moreno Duque", 208)):
        b.append(glitch(trazos(t, 52, y, 86)[0]))
    b.append(txt("(Marikima)", 54, 262, 42, ROJO, "Bold", extra='class="n"'))
    for t, y, c in (("Ingeniera informática en formación", 316, BLANCO), ("Desarrolladora full stack con enfoque", 354, BLANCO),
                    ("en ciberseguridad", 392, BLANCO), ("Creo sistemas y servicios seguros", 436, SAKURA)):
        b.append(f'<path d="{trazos(t, 55, y, 31)[0]}" fill="{c}" stroke="{NEGRO}" stroke-width="6" paint-order="stroke"/>')
    return lienzo(w, h, "Mariana Moreno Duque (Marikima). Ingeniera informática en formación. Desarrolladora full stack con enfoque en ciberseguridad. "
                        "Creo sistemas y servicios seguros. Una ciudad japonesa de neón bajo la luna roja, con pagoda, cerezos y metrocable.", "".join(b))


def ciudad():
    """Franja de ciudad para la web, sin texto."""
    w, h, rnd = 1920, 420, random.Random(2077)
    b = [torres(rnd, w, h, 150, 320, "#2c1148", .15), pagoda(1010, 420, 1.25, 5), pagoda(420, 420, .95, 5), torres(rnd, w, h, 60, 170, "#150a24", .28),
         letrero("マリキマ", 1545, 150, 32, SAKURA, 1), letrero("寿司", 920, 250, 32, ROJO, 4), letrero("音楽", 200, 190, 32, VIOLETA, 2), torii(1720, 420, 1.2),
         torres(rnd, w, h, 14, 60, NEGRO, .3, (40, 90))]
    return lienzo(w, h, "Ciudad japonesa de neón", "".join(b))


def cierre():
    w, h, rnd = 1280, 430, random.Random(31)
    b = [f'<rect width="{w}" height="{h}" fill="url(#cielo)"/>', luna(250, 170, 92), autos(), bandada(), torres(rnd, w, h, 100, 210, "#2c1148", .16),
         pagoda(1180, 430, 1.2, 4), torres(rnd, w, h, 40, 90, "#150a24", .3), metro(330, 152, 1.02), torii(150, 430, 1.1), maneki(1070, 280, .92),
         torres(rnd, w, h, 8, 30, NEGRO, .3, (40, 80)), rama(rnd, 1290, -10, 1, .95), petalos(rnd, w, 14), lluvia(rnd, w, h, 45), barrido(w, h),
         glitch(trazos("Gracias por pasar", 420, 92, 54)[0]), txt("ありがとう", 422, 142, 34, SAKURA, "JP", extra='class="n"')]
    return lienzo(w, h, "Gracias por pasar. Un metrocable cruza la ciudad de noche hasta su torre y un gato de la suerte saluda.", "".join(b))


def encabezado(titulo, jp):
    w, h, rnd = 1280, 128, random.Random(titulo)
    d1, a1 = trazos(titulo, 40, 80, 62)
    x = 40 + a1 + 34
    d2, a2 = trazos(jp, x, 76, 38, "JP")
    fin = x + a2 + 36
    linea = f"M{fin:.0f},62H{w-150}L{w-122},34H{w}"
    return lienzo(w, h, titulo, f'<path d="M14,0H{w}V{h-14}L{w-14},{h}H0V14Z" fill="#0f0a18"/>' + petalos(rnd, w, 6) + glitch(d1)
                  + f'<path class="n" d="{d2}" fill="{ROJO}"/><path d="{linea}" stroke="{MORADO}" stroke-width="3" fill="none"/><path class="p" d="{linea}" stroke="{SAKURA}" stroke-width="7" stroke-linecap="round" fill="none"/>'
                  f'<path d="M0,{h-22}H{w}" stroke="{ROJO}" stroke-width="3"/><path d="M40,{h-22}h150v8h-150z" fill="{ROJO}"/>')


def flecha(x, y, color=BLANCO):
    return f'<g transform="translate({x} {y})"><g class="fl"><path d="M-17,-12L0,4L17,-12M-17,4L0,20L17,4" stroke="{color}" stroke-width="6" fill="none" stroke-linecap="square"/></g></g>'


def esc_backend():
    escudo = f'<path d="M190,58L232,72V112Q230,146 190,164Q150,146 148,112V72Z" fill="{NEGRO}" stroke="{ROJO}" stroke-width="5"/><path d="M174,106h32v26h-32zM180,106v-10a10,10 0 0 1 20,0v10" fill="none" stroke="{SAKURA}" stroke-width="5"/>'
    paq = "".join(f'<rect class="q1" style="animation-delay:-{i*1.05:.2f}s" x="40" y="104" width="20" height="13" fill="{BLANCO}"/>' for i in range(4))
    malos = "".join(f'<path class="q2" style="animation-delay:-{i*2.1+.5}s" d="M38,98l22,22M60,98l-22,22" stroke="{ROJO}" stroke-width="6"/>' for i in range(2))
    serv = "".join(f'<rect x="282" y="{58+i*36}" width="92" height="30" fill="{NEGRO}" stroke="{MORADO}" stroke-width="4"/><circle class="t" style="animation-delay:-{i}s" cx="298" cy="{73+i*36}" r="5" fill="{ROJO}"/><path d="M314,{73+i*36}h46" stroke="{VIOLETA}" stroke-width="4"/>' for i in range(3))
    bd = f'<path d="M430,72V146Q466,168 502,146V72" fill="{NEGRO}" stroke="{SAKURA}" stroke-width="4"/><ellipse cx="466" cy="72" rx="36" ry="13" fill="{NEGRO}" stroke="{SAKURA}" stroke-width="4"/><path d="M430,97Q466,118 502,97M430,122Q466,143 502,122" stroke="{SAKURA}" stroke-width="4" fill="none"/>'
    return f'<path d="M30,111H466" stroke="{MORADO}" stroke-width="3" stroke-dasharray="6 8"/>{paq}{malos}{escudo}{serv}{bd}'


def esc_frontend():
    bl = "".join(f'<rect class="f1" style="animation-delay:{i*.18-6:.2f}s" x="{x}" y="{y}" width="{a}" height="{l}" fill="{c}"/>' for i, (x, y, a, l, c) in enumerate(
        ((70, 58, 190, 26, BLANCO), (70, 94, 150, 12, VIOLETA), (70, 114, 170, 12, VIOLETA), (70, 142, 92, 30, ROJO), (290, 58, 160, 68, MORADO), (290, 138, 74, 34, SAKURA), (376, 138, 74, 34, "#4a9bff"))))
    return (f'<path d="M46,8H474V194H46Z" fill="{NEGRO}" stroke="{MORADO}" stroke-width="5"/><path d="M46,38H474" stroke="{MORADO}" stroke-width="4"/>'
            f'<circle cx="66" cy="23" r="6" fill="{ROJO}"/><circle cx="86" cy="23" r="6" fill="{SAKURA}"/><circle cx="106" cy="23" r="6" fill="{VIOLETA}"/>{bl}'
            f'<g class="f2"><path d="M0,0L0,34L9,26L16,41L23,38L16,23L28,22Z" fill="{BLANCO}" stroke="{NEGRO}" stroke-width="3"/></g>')


def esc_ciber():
    at = "".join(f'<g transform="rotate({a})"><circle class="at" style="animation-delay:-{i*.62:.2f}s" r="7" fill="{ROJO}"/></g>' for i, a in enumerate((8, 172, 205, 336, 150)))
    return (f'<g transform="translate(260 104)"><circle r="98" fill="{NEGRO}" stroke="{MORADO}" stroke-width="4"/><circle r="66" fill="none" stroke="{MORADO}" stroke-width="2"/><path d="M-98,0H98M0,-98V98" stroke="{MORADO}" stroke-opacity=".6" stroke-width="2"/>'
            f'<g class="g" style="animation-duration:4s"><path d="M0,0L98,0A98,98 0 0 0 69,-69Z" fill="{ROJO}" opacity=".5"/><path d="M0,0H98" stroke="{ROJO}" stroke-width="4"/></g>'
            f'<circle class="t" cx="-52" cy="-40" r="6" fill="{SAKURA}"/><circle class="t" style="animation-delay:-2s" cx="48" cy="54" r="6" fill="{SAKURA}"/>{at}'
            f'<path d="M0,-50L38,-37V0Q36,32 0,50Q-36,32 -38,0V-37Z" fill="{NEGRO}" stroke="{BLANCO}" stroke-width="5"/><path d="M-17,0L-4,14L19,-14" fill="none" stroke="{SAKURA}" stroke-width="8"/></g>')


def esc_agentes():
    nodos = "".join(f'<g transform="rotate({a}) translate(92 0)"><path d="M-16,0L-8,-14H8L16,0L8,14H-8Z" fill="{NEGRO}" stroke="{ROJO if a == 180 else VIOLETA}" stroke-width="4"/><circle class="t" style="animation-delay:-{a/60}s" r="4" fill="{SAKURA}"/></g>'
                    f'<path class="p" style="animation-delay:-{a/110:.1f}s" d="M{34*math.cos(math.radians(a)):.0f},{34*math.sin(math.radians(a)):.0f}L{76*math.cos(math.radians(a)):.0f},{76*math.sin(math.radians(a)):.0f}" stroke="{BLANCO}" stroke-width="5"/>' for a in range(0, 360, 60))
    return (f'<g transform="translate(260 104)"><circle r="92" fill="none" stroke="{MORADO}" stroke-width="2" stroke-dasharray="4 9"/><circle class="gi o" r="60" fill="none" stroke="{MORADO}" stroke-width="3" stroke-dasharray="40 22"/>'
            f'<g class="g">{nodos}</g><circle r="34" fill="{NEGRO}" stroke="{ROJO}" stroke-width="5"/>{icono("claude", -19, -19, 38)}</g>')


def panel(titulo, lineas, jp, escena, color):
    """Panel grande y animado: en el README es el botón que abre una sección."""
    w, h, rnd = 1280, 250, random.Random(titulo)
    borde = f"M28,4H{w-4}V{h-28}L{w-28},{h-4}H4V28Z"
    t = ajustar(titulo, 640, 54)
    b = [f'<clipPath id="c"><path d="{borde}"/></clipPath><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="#0f0a18"/>',
         f'<path d="M700,0H{w}V{h}H600Z" fill="#1a0c2c"/><path d="M688,0h12L600,{h}h-12z" fill="{color}"/>', torres(rnd, w, h, 14, 60, "#1b0a2d", .2, (40, 90)), petalos(rnd, w, 5),
         f'<path d="M0,0H12V{h}H0Z" fill="{color}"/>', glitch(trazos(titulo, 44, 84, t)[0]), txt(jp, 46, 226, 34, color, "JP", extra='class="n"')]
    b += [txt(l, 46, 132 + i * 40, 31, "#e4d9f2") for i, l in enumerate(lineas)]
    b.append(f'<g transform="translate(690 22)">{escena}</g></g>{flecha(1238, 206)}<path d="{borde}" fill="none" stroke="{MORADO}" stroke-width="4"/><path class="d" d="{borde}" fill="none" stroke="{color}" stroke-width="7"/>')
    return lienzo(w, h, f"{titulo}. {' '.join(lineas)}", "".join(b))


PANELES = {
    "backend": lambda: panel("Backend seguro", ("Servicios y APIs con estructura", "clara y protegidos desde el diseño"), "構築", esc_backend(), ROJO),
    "frontend": lambda: panel("Frontend y Full Stack", ("Aplicaciones completas, de la", "interfaz a la base de datos"), "画面", esc_frontend(), MORADO),
    "ciberseguridad": lambda: panel("Ciberseguridad", ("Análisis, pruebas y protección", "de aplicaciones y datos"), "守護", esc_ciber(), ROJO),
    "ia": lambda: panel("Agentes de IA", ("Equipos de agentes coordinados", "para automatizar procesos"), "司令塔", esc_agentes(), MORADO),
}
CAJAS = {"backend": ("Backend y APIs", "Servicios y lógica de negocio", ("java", "spring", "python", "postman")),
         "ciberseguridad": ("Ciberseguridad", "Desarrollo seguro y análisis", ("owasp", "springsec", "jwt", "burp", "zap", "wireshark", "kali", "trivy")),
         "ia": ("IA y automatización", "Agentes y flujos de trabajo", ("claude", "openai", "n8n")),
         "frontend": ("Frontend", "Interfaces web", ("typescript", "javascript", "react", "next", "tailwind", "html", "css")),
         "datos": ("Bases de datos", "Relacionales y no relacionales", ("postgres", "mongo", "redis")),
         "infra": ("Infraestructura", "Contenedores y colaboración", ("docker", "kubernetes", "linux", "git", "github"))}
def poster():
    """Tito y Pulgoso se turnan con un glitch, entre Makima e Itachi. Formato vertical para ir junto al texto."""
    w, h, rnd = 640, 1240, random.Random(77)
    borde = f"M30,5H{w-5}V{h-30}L{w-30},{h-5}H5V30Z"
    franjas = [(rnd.randint(470, 1040), rnd.randint(24, 62), rnd.choice((-1, 1)) * rnd.randint(40, 120)) for _ in range(7)]
    # Ciclo de 7 s, 3,5 por gato: Tito, corte con glitch, Pulgoso, corte con glitch. Sin animación se queda Tito.
    css = """.ta{animation:ta 7s steps(1) infinite}@keyframes ta{0%,46%{opacity:1}46.8%{opacity:0}47.6%{opacity:1}48.6%,97%{opacity:0}97.8%{opacity:1}98.5%{opacity:0}99.3%,100%{opacity:1}}
.pg{opacity:0;animation:pg 7s steps(1) infinite}@keyframes pg{0%,46%{opacity:0}46.8%{opacity:1}47.6%{opacity:0}48.6%,97%{opacity:1}97.8%{opacity:0}98.5%{opacity:1}99.3%,100%{opacity:0}}
.gl{opacity:0;animation:gl 3.5s steps(1) infinite}@keyframes gl{0%,86%{opacity:0}87%{opacity:1;transform:translateX(var(--x))}91%{opacity:1;transform:translateX(calc(var(--x)*-.7))}95%{opacity:1;transform:translateX(calc(var(--x)*.4))}97%,100%{opacity:0}}
.sa{animation:sa 3.5s steps(1) infinite}@keyframes sa{0%,86%,98%,100%{transform:none}88%{transform:translateX(-22px) skewX(-4deg)}92%{transform:translateX(26px) skewX(5deg)}95.5%{transform:translateX(-10px)}}"""
    def gato(clase, nombre, foto, lema):
        return f'<g class="{clase}">{foto}</g>', f'<g class="{clase}">{glitch(trazos(nombre, 44, 1150, 104)[0])}{txt(lema, 46, 1200, 37, SAKURA)}</g>'
    tito, n1 = gato("ta", "Tito", f'<image x="-50" y="352" width="720" height="960" href="{incrustar("assets/foto/tito-luz.webp")}"/><image x="-50" y="352" width="720" height="960" href="{incrustar("assets/foto/tito-recorte.webp")}"/>', "Mi compañero especial")
    pulgoso, n2 = gato("pg", "Pulgoso", f'<image x="-12" y="402" width="698" height="698" href="{incrustar("assets/foto/pulgoso-luz.webp")}"/><image x="11" y="425" width="652" height="652" href="{incrustar("assets/foto/pulgoso-recorte.webp")}"/>', "Mi otro compañero especial")
    cortes = "".join(f'<clipPath id="f{i}"><rect x="-200" y="{y}" width="1040" height="{a}"/></clipPath><g class="gl" style="--x:{x}px"><use href="#gatos" clip-path="url(#f{i})"/></g>' for i, (y, a, x) in enumerate(franjas))
    barras = "".join(f'<rect class="gl" style="--x:{-x}px" x="{rnd.randint(0,260)}" y="{y+a}" width="{rnd.randint(160,420)}" height="{rnd.choice((5,9,14))}" fill="{rnd.choice((ROJO,MORADO,BLANCO))}"/>' for y, a, x in franjas)
    b = [f'<style>{css}</style><clipPath id="c"><path d="{borde}"/></clipPath><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="url(#cielo)"/>', luna(320, 270, 178), autos(), pagoda(70, 860, 1, 5),
         torres(rnd, w, 860, 60, 190, "#2c1148", .2), f'<image y="0" width="640" height="640" href="{incrustar("assets/foto/duo-anime.webp")}"/>',
         f'<g class="sa"><g id="gatos">{tito}{pulgoso}</g></g>{cortes}{barras}',
         f'<rect y="900" width="{w}" height="340" fill="url(#piso)"/><rect y="960" width="{w}" height="280" fill="url(#piso)"/><rect y="1010" width="{w}" height="150" fill="url(#piso)"/><path d="M0,1160H{w}V{h}H0Z" fill="{NEGRO}"/>',
         petalos(rnd, w, 16), lluvia(rnd, w, h, 34), barrido(w, h), letrero("家族", 66, 900, 44, ROJO, 1), n1, n2,
         f'</g><path d="{borde}" fill="none" stroke="{MORADO}" stroke-width="5"/><path class="d" d="{borde}" fill="none" stroke="{ROJO}" stroke-width="9"/>']
    return lienzo(w, h, "Póster cyberpunk de Tito y Pulgoso, mis dos gatos, que se turnan con un efecto glitch entre Makima e Itachi.", "".join(b))


def estacion(n, nombre, jp, ultima, primera):
    """Pieza del mapa del metro: juntas forman una línea continua. Cada una enlaza a su sección."""
    w, h = 220, 132
    ini, fin = (110 if primera else 0), (110 if ultima else w)
    k = ajustar(nombre, 200, 30)
    return lienzo(w, h, nombre, f'<path d="M{ini},44H{fin}" stroke="{MORADO}" stroke-width="10"/><path class="p" style="animation-delay:-{n*.4:.1f}s" d="M{ini},44H{fin}" stroke="{SAKURA}" stroke-width="5"/>'
                  f'<circle cx="110" cy="44" r="27" fill="{NEGRO}" stroke="{ROJO}" stroke-width="6"/>{txt(str(n), 110, 55, 32, BLANCO, "Bold", "m")}'
                  f'{txt(nombre, 110, 100, k, BLANCO, "Bold", "m")}{txt(jp, 110, 126, 19, ROJO, "JP", "m")}')


def cinta(w):
    """Barra de sushi con las herramientas, sin movimiento. w=1280 para computador y w=640 para celular."""
    movil = w < 1000
    ini, paso, por_fila = (0, 160, 4) if movil else (290, 121, 8)
    alto = 140 if movil else 152
    b, y = [], 14
    for i, (nombre, _, ks) in enumerate(CAJAS.values()):
        color, filas = (ROJO, MORADO)[i % 2], -(-len(ks) // por_fila)
        if movil:
            b.append(f'<path d="M4,{y+8}h12v40h-12z" fill="{color}"/>' + txt(nombre, 32, y + 42, 36, BLANCO, "Bold"))
        else:
            lineas = partir(nombre, 236, 32, "Bold")
            b.append(f'<path d="M0,{y}H{ini-30}L{ini-6},{y+24}V{y+alto-10}H0Z" fill="#1a0c2c"/><path d="M0,{y}H12V{y+alto-10}H0Z" fill="{color}"/>')
            b += [txt(l, 36, y + 82 + q * 36 - 18 * (len(lineas) - 1), 32, BLANCO, "Bold") for q, l in enumerate(lineas)]
        cy = y + (56 if movil else 0)
        for f in range(filas):
            b.append(f'<path d="M{ini},{cy+f*alto+96}H{w}" stroke="{color}" stroke-opacity=".45" stroke-width="3"/>')
        for j, k in enumerate(ks):
            x, yy = ini + (j % por_fila) * paso + paso / 2, cy + j // por_fila * alto
            b.append(f'<ellipse cx="{x}" cy="{yy+84}" rx="50" ry="12" fill="{color}"/><ellipse cx="{x}" cy="{yy+78}" rx="50" ry="12" fill="#2a1540" stroke="{SAKURA}" stroke-width="2.5"/>'
                     + icono(k, x - 26, yy + 18, 52) + txt(ICONOS[k]["nombre"], x, yy + 126, ajustar(ICONOS[k]["nombre"], paso - 8, 24), BLANCO, "Bold", "m"))
        y = cy + filas * alto + (14 if movil else 0)
    h = y + 10
    borde = f"M24,4H{w-4}V{h-24}L{w-24},{h-4}H4V24Z"
    return lienzo(w, h, "Mis herramientas en una barra de sushi. " + ". ".join(f'{n}: {", ".join(ICONOS[k]["nombre"] for k in ks)}' for n, _, ks in CAJAS.values()),
                  f'<clipPath id="c"><path d="{borde}"/></clipPath><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="#0f0a18"/>{"".join(b)}</g><path d="{borde}" fill="none" stroke="{MORADO}" stroke-width="4"/>')


PARADAS = (("2024 – 2025", "Soporte técnico", "Núcleo Software"), ("2026 – Actualidad", "Backend Java", "Aplicaciones empresariales"), ("Próxima parada", "Tu proyecto", "Hablemos de trabajo"))


def linea(movil=False):
    """La experiencia como línea de metro."""
    w, h, rnd = (640, 560, random.Random(4)) if movil else (1280, 330, random.Random(4))
    b = [f'<rect width="{w}" height="{h}" fill="url(#cielo)"/>', torres(rnd, w, h, 20, 90 if movil else 60, "#1b0a2d", .3)]
    if movil:
        via = f"M70,60V{h-90}"
        puntos = [(70, 80 + i * 180) for i in range(3)]
        cab = f'<g style="animation:tv 9s ease-in-out infinite">{cabina(70, 40)}</g><style>@keyframes tv{{0%,8%{{transform:none}}42%,54%{{transform:translateY(180px)}}90%,100%{{transform:translateY(345px)}}}}</style>'
    else:
        via = "M60,96H1220"
        puntos = [(200, 96), (620, 96), (1040, 96)]
        cab = f'<g style="animation:th 9s ease-in-out infinite">{cabina(200, 22)}</g><style>@keyframes th{{0%,8%{{transform:none}}42%,54%{{transform:translateX(420px)}}90%,100%{{transform:translateX(840px)}}}}</style>'
    b.append(f'<path d="{via}" stroke="{MORADO}" stroke-width="12"/><path class="p" d="{via}" stroke="{SAKURA}" stroke-width="6"/>')
    for i, ((x, y), (a, c, d)) in enumerate(zip(puntos, PARADAS)):
        ult = i == 2
        b.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{ROJO if ult else NEGRO}" class="{"ojo" if ult else ""}" stroke="{ROJO}" stroke-width="7"/>')
        if movil:
            b += [txt(a, 130, y - 14, 29, SAKURA, "Bold"), txt(c, 130, y + 28, 42, BLANCO, "Bold"), txt(d, 130, y + 64, 29, VIOLETA)]
        else:
            b += [txt(a, x, 166, 28, SAKURA, "Bold", "m"), txt(c, x, 212, 42, BLANCO, "Bold", "m"), txt(d, x, 250, 28, VIOLETA, "Medium", "m")]
    return lienzo(w, h, "Mi experiencia como línea de metro. " + ". ".join(", ".join(x) for x in PARADAS), "".join(b) + cab + petalos(rnd, w, 6))


BOLETOS = {"ingenieria": ("Ingeniería Informática", "Politécnico Colombiano Jaime Isaza Cadavid", "EN CURSO", ROJO), "ciberseguridad": ("Analista en Ciberseguridad", "Coursera", "CURSO", MORADO),
           "datos": ("Análisis y Visualización de Datos con Power BI", "Universidad de Medellín", "DIPLOMATURA", MORADO), "innovacion": ("CUEE Innovación 2.0", "Innovación y trabajo colaborativo", "BOOTCAMP", ROJO)}


def boleto(titulo, lugar, sello, color):
    """Boleto de tren japonés con sello."""
    w, h = 620, 270
    c = f"M6,6H{w-6}V110A25,25 0 0 0 {w-6},160V{h-6}H6V160A25,25 0 0 0 6,110Z"
    lt, ll = partir(titulo, 430, 38, "Bold"), partir(lugar, 330, 26)
    b = [f'<path d="{c}" fill="#140a22" stroke="{color}" stroke-width="5"/><path d="M118,22V{h-22}" stroke="{VIOLETA}" stroke-width="3" stroke-dasharray="4 11"/>', txt("学", 68, 118, 56, color, "JP", "m", 'class="n"') + txt("歴", 68, 188, 56, color, "JP", "m", 'class="n"')]
    b += [txt(l, 146, 66 + i * 42, 38, BLANCO, "Bold") for i, l in enumerate(lt)]
    y = 66 + len(lt) * 42
    b += [txt(l, 147, y + 6 + i * 31, 26, VIOLETA) for i, l in enumerate(ll)]
    b.append(f'<g transform="translate(528 196) rotate(-12)"><g class="ojo"><circle r="54" fill="none" stroke="{ROJO}" stroke-width="5"/><circle r="46" fill="none" stroke="{ROJO}" stroke-width="2"/>{txt(sello, 0, 7, ajustar(sello, 82, 22), ROJO, "Bold", "m")}</g></g>'
             f'<path class="d" d="{c}" fill="none" stroke="{SAKURA}" stroke-width="6"/>')
    return lienzo(w, h, f"{titulo}. {lugar}. {sello.capitalize()}", "".join(b))


TABLILLAS = {"equipo": ("En equipo", "協力", ("Escucho otras", "perspectivas,", "comparto ideas y", "comunico con claridad"), ROJO), "metodo": ("Con método", "作品", ("Trabajo con Scrum,", "documento, pruebo", "y mejoro lo que", "construyo"), MORADO),
             "mejora": ("En mejora", "学習", ("Asumo retos,", "reconozco lo que debo", "aprender y trabajo", "para conseguirlo"), SAKURA)}


def tablilla(titulo, jp, lineas, color):
    """Ema: tablilla de madera de los templos, que se mece colgada."""
    w, h = 400, 430
    c = "M60,120L200,66L340,120V372H60Z"
    s = "".join(txt(l, 200, 226 + i * 34, 24, "#e4d9f2", "Medium", "m") for i, l in enumerate(lineas))
    retraso = len(titulo) * .37
    return lienzo(w, h, f"{titulo}. {' '.join(lineas)}", f'<path d="M20,22H380" stroke="{ROJO}" stroke-width="10"/><path d="M30,40H370" stroke="{ROJO}" stroke-width="4"/><g transform="translate(200 22)"><g class="fa" style="animation-duration:3.6s;animation-delay:-{retraso:.1f}s"><g transform="translate(-200 -22) scale(1.0)">'
                  f'<path d="M200,22L150,86M200,22L250,86" stroke="{SAKURA}" stroke-width="4"/><path d="{c}" transform="translate(8 9)" fill="{color}" opacity=".4"/><path d="{c}" fill="#160b25" stroke="{color}" stroke-width="5"/>'
                  f'{txt(jp, 200, 134, 30, color, "JP", "m", chr(99)+"lass=" + chr(34) + "n" + chr(34))}{txt(titulo, 200, 184, 38, BLANCO, "Bold", "m")}{s}<path d="M200,372V400M188,400H212V420H188Z" stroke="{color}" stroke-width="4" fill="{ROJO}"/></g></g></g>')


def cubo(p):
    w, h = 400, 452
    x0, y0, lado, alto, dx, dy = 14, 66, 316, 336, 52, -44
    x1, y1 = x0 + lado, y0 + alto
    frente = f"M{x0},{y0}H{x1}V{y1}H{x0}Z"
    s = [f'<ellipse cx="196" cy="432" rx="150" ry="12" fill="{MORADO}" opacity=".45"/><g class="b">',
         f'<path d="M{x0},{y0}l{dx},{dy}H{x1+dx}L{x1},{y0}Z" fill="#3a1766"/>',
         f'<path d="M{x1},{y0}l{dx},{dy}V{y1+dy}L{x1},{y1}Z" fill="#8f1029"/>',
         f'<path d="M{x0+40},{y0-12}h90l16,-14h110M{x0+70},{y0-26}h50" stroke="{VIOLETA}" stroke-width="2" fill="none"/>',
         "".join(f'<path class="t" style="animation-delay:-{i*.7}s" d="M{x1+12},{y0+30+i*44}l28,-24v14l-28,24z" fill="{ROJO}"/>' for i in range(7)),
         f'<path d="{frente}" fill="#0f0a18"/><clipPath id="f"><path d="{frente}"/></clipPath>'
         f'<g clip-path="url(#f)"><rect class="s" x="{x0}" y="{y0-10}" width="{lado}" height="34" fill="{MORADO}" opacity=".16"/></g>']
    tam = 32
    titulo = partir(p["nombre"], lado - 40, tam, "Bold")
    y = y0 + 46
    for l in titulo:
        s.append(glitch(trazos(l, x0 + 20, y, tam)[0]))
        y += 36
    y += 2
    # La letra más grande con la que la frase cabe entera
    letra = next((k for k in (25, 23, 21, 19.5) if y + len(partir(p["frase"], lado - 40, k)) * k * 1.26 < y1 - 84), 19.5)
    for l in partir(p["frase"], lado - 40, letra):
        s.append(txt(l, x0 + 20, y, letra, "#e4d9f2"))
        y += letra * 1.26
    if y > y1 - 78:
        raise SystemExit(f'La frase de "{p["nombre"]}" no cabe en el cubo: acórtala')
    s.append(f'<path d="M{x0},{y1-88}H{x1}" stroke="{MORADO}" stroke-width="2"/>')
    for i, k in enumerate(p["stack"]):
        s.append(icono(k, x0 + 20 + i * 50, y1 - 78, 34))
    if p["repo"]:
        s.append(txt("Abrir repositorio →", x0 + 20, y1 - 15, 18, ROJO, "Bold"))
    else:
        es, jp = {"pronto": ("Muy pronto", "近日公開"), "privado": ("Repositorio privado", "非公開"), "academico": ("Proyecto académico", "大学")}[p["estado"]]
        ancho = trazos(es, 0, 0, 19)[1]
        s.append(txt(es, x0 + 20, y1 - 15, 19, SAKURA, "Bold") + txt(jp, x0 + 34 + ancho, y1 - 15, 18, ROJO, "JP", extra='class="n"'))
    s.append(f'<path d="{frente}" fill="none" stroke="{MORADO}" stroke-width="3"/><path class="d" d="{frente}" fill="none" stroke="{ROJO}" stroke-width="5"/></g>')
    usa = ", ".join(ICONOS[k]["nombre"] for k in p["stack"])
    return lienzo(w, h, f'{p["nombre"]}. {p["frase"]} Herramientas: {usa}.', "".join(s))


def boton(texto, color, dibujo):
    return lienzo(300, 72, texto, f'<path d="M16,3H297V54L282,69H3V16Z" fill="{NEGRO}" stroke="{color}" stroke-width="3"/>'
                  f'<path class="d" d="M16,3H297V54L282,69H3V16Z" fill="none" stroke="{BLANCO}" stroke-width="3"/>{dibujo}' + txt(texto, 76, 45, 26, BLANCO, "Bold"))


AGENTES = (("product-analyst", "Entiende el problema"), ("software-architect", "Diseña la solución"), ("backend-engineer", "Construye la API"),
           ("security-reviewer", "Busca cómo romperla"), ("qa-engineer", "La pone a prueba"), ("devops-engineer", "La lleva a producción"))


def agentes():
    w, h = 1280, 500
    b = [f'<rect width="{w}" height="{h}" fill="#0f0a18"/>']
    for i in range(0, w, 64):
        b.append(f'<path d="M{i},0V{h}" stroke="{MORADO}" stroke-opacity=".12"/>')
    for i, (n, q) in enumerate(AGENTES):
        y = 48 + i * 81
        c = ROJO if n == "security-reviewer" else MORADO
        ruta = f"M640,250C740,250 740,{y} 838,{y}"
        b.append(f'<path d="{ruta}" stroke="{c}" stroke-opacity=".6" stroke-width="2.5" fill="none"/>'
                 f'<path class="p" style="animation-delay:-{i*.5}s" d="{ruta}" stroke="{BLANCO}" stroke-width="6" stroke-linecap="round" fill="none"/>'
                 f'<path d="M850,{y-31}H1250V{y+19}L1238,{y+31}H838V{y-19}Z" fill="{NEGRO}" stroke="{c}" stroke-width="2.5"/>'
                 + txt(n, 858, y - 3, 24, BLANCO, "Bold") + txt(q, 858, y + 21, 20, VIOLETA))
    b.append(f'<path d="M232,250H360" stroke="{ROJO}" stroke-width="3"/><path class="p" d="M232,250H360" stroke="{BLANCO}" stroke-width="7" stroke-linecap="round"/>')
    b.append(luna(132, 226, 72) + cuervo(62, 160, .56) + txt("Yo dirijo", 132, 392, 30, BLANCO, "Bold", "m") + txt("指揮", 132, 432, 28, ROJO, "JP", "m", 'class="n"'))
    b.append(f'<path d="M374,196H640V290L626,304H360V210Z" fill="{NEGRO}" stroke="{ROJO}" stroke-width="3"/>' + icono("claude", 382, 216, 30)
             + txt("Orquestador", 424, 240, 28, BLANCO, "Bold") + txt("Reparte, integra y", 382, 270, 21, VIOLETA) + txt("verifica el trabajo", 382, 293, 21, VIOLETA))
    return lienzo(w, h, "Así trabajo con agentes: yo dirijo, un orquestador reparte e integra, y los especialistas hacen su parte: "
                  + "; ".join(f"{n}, {q.lower()}" for n, q in AGENTES) + ".", "".join(b))


def portada(nombre, frase, estado, stack):
    if estado not in ("idea", "construccion", "lista"):
        raise SystemExit("Estado no válido: usa idea, construccion o lista")
    if malos := [k for k in stack if k not in ICONOS]:
        raise SystemExit(f"Sin icono: {', '.join(malos)}. Disponibles: {', '.join(ICONOS)}")
    w, h, rnd = 1280, 400, random.Random(nombre)
    etiqueta = {"idea": "Luna nueva: es una idea", "construccion": "Cuarto creciente: en construcción", "lista": "Luna llena: lista para usar"}[estado]
    b = [f'<rect width="{w}" height="{h}" fill="url(#cielo)"/>', luna(1050, 168, 118, estado), autos(),
         torres(rnd, w, h, 60, 150, "#2c1148", .18, evitar=(930, 1170, 90)), pagoda(860, 400, .8, 4), torres(rnd, w, h, 20, 80, "#120820", .3),
         f'<path d="M985,284H1135V292H1066L1070,400H1050L1054,292H985Z" fill="{NEGRO}"/>', cuervo(992, 175, .64), rama(rnd, 1290, -10, 1, .9), petalos(rnd, w, 12), lluvia(rnd, w, h, 45), barrido(w, h),
         glitch(trazos(nombre, 60, 122, ajustar(nombre, 790, 82))[0]), txt(frase, 63, 176, ajustar(frase, 790, 32, "Medium")),
         txt(etiqueta, 63, 220, 25, VIOLETA)]
    for i, k in enumerate(stack):
        b.append(f'<path d="M{70+i*76},250h56v48l-8,8h-56v-48z" fill="{NEGRO}" stroke="{MORADO}" stroke-width="2"/>' + icono(k, 77 + i * 76, 260, 36))
    return lienzo(w, h, f"{nombre}: {frase}. {etiqueta}. Herramientas: {', '.join(ICONOS[k]['nombre'] for k in stack)}.", "".join(b))


def perfil():
    a = RAIZ / "assets"
    for d in ("cubos", "iconos", "botones", "titulos", "paneles", "boletos", "tablillas", "mapa"):
        (a / d).mkdir(exist_ok=True)
    piezas = {"banner": banner(), "agentes": agentes(), "ciudad": ciudad(), "cierre": cierre(), "poster": poster(), "cinta": cinta(1280), "cinta-movil": cinta(640), "linea": linea(), "linea-movil": linea(True),
              "metro": lienzo(700, 262, "Metrocable entre dos estaciones", metro(0, 0)), "gato": lienzo(260, 232, "Gato de la suerte", maneki(100, 88)),
              "farol": lienzo(90, 130, "Farol", farol(45, 2)), "rama": lienzo(340, 190, "Rama de cerezo", rama(random.Random(5), 335, 6)),
              "luna": lienzo(700, 700, "Luna roja", luna(350, 350, 208)), "cuervo": lienzo(250, 180, "Cuervo", cuervo(3, 0, 1)),
              "botones/linkedin": boton("LinkedIn", "#4a9bff", txt("in", 24, 49, 38, "#4a9bff", "Bold")),
              "botones/whatsapp": boton("WhatsApp", ICONOS["whatsapp"]["color"], icono("whatsapp", 26, 19, 34))}
    piezas |= {f"titulos/{n}": encabezado(t, j) for n, t, j in (("acerca", "Acerca de mí", "自己紹介"), ("construir", "Lo que me gusta construir", "構築"),
                                                              ("herramientas", "Mi caja de herramientas", "道具"), ("proyectos", "Proyectos", "作品"), ("experiencia", "Mi experiencia", "経験"),
                                                              ("formacion", "Formación", "学歴"), ("trabajar", "Mi forma de trabajar", "協力"), ("juntos", "¿Trabajamos juntos?", "仕事"))}
    piezas |= {f"cubos/{p['id']}": cubo(p) for p in PROYECTOS}
    piezas |= {f"paneles/{k}": f() for k, f in PANELES.items()} | {f"boletos/{k}": boleto(*v) for k, v in BOLETOS.items()} | {f"tablillas/{k}": tablilla(*v) for k, v in TABLILLAS.items()}
    mapa = (("acerca", "Acerca de mí", "自己紹介"), ("proyectos", "Proyectos", "作品"), ("construir", "Construyo", "構築"), ("herramientas", "Herramientas", "道具"), ("experiencia", "Experiencia", "経験"), ("contacto", "Contacto", "仕事"))
    piezas |= {f"mapa/{k}": estacion(i, n, j, i == len(mapa), i == 1) for i, (k, n, j) in enumerate(mapa, 1)}
    for n, svg in piezas.items():
        (a / f"{n}.svg").write_text(svg, encoding="utf-8")
    web = RAIZ.parent / "marikima.github.io"
    if web.is_dir():
        (web / "arte").mkdir(exist_ok=True)
        for n in ("ciudad", "luna", "agentes", "metro", "gato", "farol", "rama"):
            (web / f"arte/{n}.svg").write_text(piezas[n], encoding="utf-8")
        for f in (a / "foto").glob("tito.webp"):
            (web / "arte" / f.name).write_bytes(f.read_bytes())
        (web / "datos.js").write_text(f"const PROYECTOS={json.dumps(PROYECTOS, ensure_ascii=False, indent=1)};\n"
                                      f"const ICONOS={json.dumps(ICONOS, ensure_ascii=False)};\n", encoding="utf-8")
    print(f"{len(piezas)} piezas generadas")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["perfil"]:
        perfil()
    elif len(a) == 6 and a[0] == "portada":
        Path(a[5]).write_text(portada(a[1], a[2], a[3], [k for k in a[4].split(",") if k]), encoding="utf-8")
    else:
        raise SystemExit(__doc__)
