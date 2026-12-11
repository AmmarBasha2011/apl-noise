"""مولّد تلقائياً — مكتبة noise لـ APL.

مكتبة noise للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية noise، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOISE_FUNCS = {
    "نويس_بيرلين_أساس_نويس": "noise.perlin.BaseNoise",
    "نويس_بيرلين_أساس_نويس_راندوميز": "noise.perlin.BaseNoise.randomize",
    "نويس_بيرلين_تيليبل_نويس": "noise.perlin.TileableNoise",
    "نويس_بيرلين_تيليبل_نويس_نويس_3": "noise.perlin.TileableNoise.noise3",
    "نويس_بيرلين_جراد_3": "noise.perlin.grad3",
    "نويس_بيرلين_سيمبليكس_نويس": "noise.perlin.SimplexNoise",
    "نويس_بيرلين_سيمبليكس_نويس_نويس_2": "noise.perlin.SimplexNoise.noise2",
    "نويس_بيرلين_سيمبليكس_نويس_نويس_3": "noise.perlin.SimplexNoise.noise3",
    "نويس_بيرلين_ليرب": "noise.perlin.lerp",
}

NOISE_CONSTS = {
}

IMPORT_MODULES = ['noise', 'noise.perlin']
IMPORT_CHECK = r"(?<![\w.])(?:noise)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOISE_HELP = [
    "# noise - مكتبة noise للغة APL",
]

_NOISE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _noise_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOISE_CONSTS:
        return NOISE_CONSTS[word]
    if word in NOISE_FUNCS:
        return NOISE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOISE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOISE_TOKEN.sub(_noise_replace, text)
