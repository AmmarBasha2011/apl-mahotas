"""مولّد تلقائياً — مكتبة mahotas لـ APL.

مكتبة mahotas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mahotas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAHOTAS_FUNCS = {
    "ماهوتاس_بوليجون_سطر": "mahotas.polygon.line",
    "ماهوتاس_بوليجون_فيل_بوليجون": "mahotas.polygon.fill_polygon",
    "ماهوتاس_بوليجون_فيل_كونفيكسهول": "mahotas.polygon.fill_convexhull",
    "ماهوتاس_بوليجون_كونفيكسهول": "mahotas.polygon.convexhull",
    "ماهوتاس_ثريشولدينج_بيرنسين": "mahotas.thresholding.bernsen",
    "ماهوتاس_ثريشولدينج_جبيرنسين": "mahotas.thresholding.gbernsen",
    "ماهوتاس_ثريشولدينج_رك": "mahotas.thresholding.rc",
    "ماهوتاس_ثريشولدينج_سوفت_ثريشولد": "mahotas.thresholding.soft_threshold",
    "ماهوتاس_ثريشولدينج_وتسو": "mahotas.thresholding.otsu",
    "ماهوتاس_ديموس_حمّل": "mahotas.demos.load",
    "ماهوتاس_ديموس_نوكلير_يماج": "mahotas.demos.nuclear_image",
    "ماهوتاس_ديموس_يماج_مسار": "mahotas.demos.image_path",
    "ماهوتاس_ريسيز_ريسيز_إلى": "mahotas.resize.resize_to",
    "ماهوتاس_ريسيز_ريسيز_رجب_إلى": "mahotas.resize.resize_rgb_to",
    "ماهوتاس_ريسيز_يمريسيز": "mahotas.resize.imresize",
    "ماهوتاس_سيتاتيون": "mahotas.citation",
    "ماهوتاس_سيجمينتاتيون_جفورونوي": "mahotas.segmentation.gvoronoi",
    "ماهوتاس_سيجمينتاتيون_سليك": "mahotas.segmentation.slic",
    "ماهوتاس_فيتوريس_تيكستور_كوكورينك": "mahotas.features.texture.cooccurence",
    "ماهوتاس_فيتوريس_تيكستور_هاراليك": "mahotas.features.texture.haralick",
    "ماهوتاس_فيتوريس_تيكستور_هاراليك_فيتوريس": "mahotas.features.texture.haralick_features",
    "ماهوتاس_فيتوريس_سورف_ديسكريبتورس": "mahotas.features.surf.descriptors",
    "ماهوتاس_فيتوريس_سورف_دينس": "mahotas.features.surf.dense",
    "ماهوتاس_فيتوريس_سورف_سورف": "mahotas.features.surf.surf",
    "ماهوتاس_فيتوريس_سورف_شو_سورف": "mahotas.features.surf.show_surf",
    "ماهوتاس_فيتوريس_سورف_ينتيجرال": "mahotas.features.surf.integral",
    "ماهوتاس_فيتوريس_سورف_ينتيريست_بوينتس": "mahotas.features.surf.interest_points",
    "ماهوتاس_فيتوريس_شاب_راوندنيس": "mahotas.features.shape.roundness",
    "ماهوتاس_فيتوريس_شاب_يكسينتريسيتي": "mahotas.features.shape.eccentricity",
    "ماهوتاس_فيتوريس_شاب_يليبس_اكسيس": "mahotas.features.shape.ellipse_axes",
    "ماهوتاس_فيتوريس_كلي_اقرأ_بو": "mahotas.features_cli.read_bw",
    "ماهوتاس_فيتوريس_كلي_برينت_خطأ": "mahotas.features_cli.print_error",
    "ماهوتاس_فيتوريس_كلي_مين": "mahotas.features_cli.main",
    "ماهوتاس_فيتوريس_مومينتس_مومينتس": "mahotas.features.moments.moments",
    "ماهوتاس_كولورس_رجب_2_جري": "mahotas.colors.rgb2grey",
    "ماهوتاس_كولورس_رجب_2_سيبيا": "mahotas.colors.rgb2sepia",
    "ماهوتاس_كولورس_رجب_2_كسيز": "mahotas.colors.rgb2xyz",
    "ماهوتاس_كولورس_رجب_2_لاب": "mahotas.colors.rgb2lab",
    "ماهوتاس_كولورس_كسيز_2_رجب": "mahotas.colors.xyz2rgb",
    "ماهوتاس_كولورس_كسيز_2_لاب": "mahotas.colors.xyz2lab",
    "ماهوتاس_لابيليد_احذف_بورديرينج": "mahotas.labeled.remove_bordering",
    "ماهوتاس_لابيليد_احذف_ريجيونس": "mahotas.labeled.remove_regions",
    "ماهوتاس_لابيليد_احذف_ريجيونس_وهير": "mahotas.labeled.remove_regions_where",
    "ماهوتاس_لابيليد_بوبيريم": "mahotas.labeled.bwperim",
    "ماهوتاس_لابيليد_بوردير": "mahotas.labeled.border",
    "ماهوتاس_لابيليد_بورديرس": "mahotas.labeled.borders",
    "ماهوتاس_لابيليد_بوكس": "mahotas.labeled.bbox",
    "ماهوتاس_لابيليد_بيريميتير": "mahotas.labeled.perimeter",
    "ماهوتاس_لابيليد_ريلابيل": "mahotas.labeled.relabel",
    "ماهوتاس_لابيليد_صفّي_لابيليد": "mahotas.labeled.filter_labeled",
    "ماهوتاس_لابيليد_لابيل": "mahotas.labeled.label",
    "ماهوتاس_لابيليد_لابيليد_أدنى": "mahotas.labeled.labeled_min",
    "ماهوتاس_لابيليد_لابيليد_أقصى": "mahotas.labeled.labeled_max",
    "ماهوتاس_لابيليد_لابيليد_حجم": "mahotas.labeled.labeled_size",
    "ماهوتاس_لابيليد_لابيليد_مجموع": "mahotas.labeled.labeled_sum",
    "ماهوتاس_لابيليد_هل_سام_لابيلينج": "mahotas.labeled.is_same_labeling",
    "ماهوتاس_مورف_أغلق": "mahotas.morph.close",
    "ماهوتاس_مورف_أغلق_هوليس": "mahotas.morph.close_holes",
    "ماهوتاس_مورف_افتح": "mahotas.morph.open",
    "ماهوتاس_مورف_توفات_أغلق": "mahotas.morph.tophat_close",
    "ماهوتاس_مورف_توفات_افتح": "mahotas.morph.tophat_open",
    "ماهوتاس_مورف_جلب_ستروكتورينج_يليم": "mahotas.morph.get_structuring_elem",
    "ماهوتاس_مورف_ديسك": "mahotas.morph.disk",
    "ماهوتاس_مورف_ديلات": "mahotas.morph.dilate",
    "ماهوتاس_مورف_ريجماكس": "mahotas.morph.regmax",
    "ماهوتاس_مورف_ريجمين": "mahotas.morph.regmin",
    "ماهوتاس_مورف_سوبم": "mahotas.morph.subm",
    "ماهوتاس_مورف_سيركل_سي": "mahotas.morph.circle_se",
    "ماهوتاس_مورف_سيرود": "mahotas.morph.cerode",
    "ماهوتاس_مورف_كديلات": "mahotas.morph.cdilate",
    "ماهوتاس_مورف_كواتيرشيد": "mahotas.morph.cwatershed",
    "ماهوتاس_مورف_لوكماكس": "mahotas.morph.locmax",
    "ماهوتاس_مورف_لوكمين": "mahotas.morph.locmin",
    "ماهوتاس_مورف_ماجوريتي_صفّي": "mahotas.morph.majority_filter",
    "ماهوتاس_مورف_هيتميس": "mahotas.morph.hitmiss",
    "ماهوتاس_مورف_يرود": "mahotas.morph.erode",
    "ماهوتاس_هيستوجرام_فولهيستوجرام": "mahotas.histogram.fullhistogram",
    "ماهوتاس_يدج_دوج": "mahotas.edge.dog",
    "ماهوتاس_يدج_سوبيل": "mahotas.edge.sobel",
    "ماهوتاس_ينتيربولات_زوم": "mahotas.interpolate.zoom",
    "ماهوتاس_ينتيربولات_سبلين_صفّي": "mahotas.interpolate.spline_filter",
    "ماهوتاس_ينتيربولات_سبلين_صفّي_1_د": "mahotas.interpolate.spline_filter1d",
    "ماهوتاس_ينتيربولات_شيفت": "mahotas.interpolate.shift",
    "ماهوتاس_يو_بيل_يمريد": "mahotas.io.pil.imread",
    "ماهوتاس_يو_بيل_يمساف": "mahotas.io.pil.imsave",
    "ماهوتاس_يو_خطأ_يمريد": "mahotas.io.error_imread",
    "ماهوتاس_يو_خطأ_يمساف": "mahotas.io.error_imsave",
}

MAHOTAS_CONSTS = {
    "ماهوتاس_ديموس_مورفولوجي_T": "mahotas.demos.morphology.T",
    "ماهوتاس_فيتوريس_كلي_END": "mahotas.features_cli.END",
    "ماهوتاس_فيتوريس_كلي_GREEN": "mahotas.features_cli.GREEN",
    "ماهوتاس_فيتوريس_كلي_LIGHT_بوربل": "mahotas.features_cli.LIGHT_PURPLE",
    "ماهوتاس_فيتوريس_كلي_RED": "mahotas.features_cli.RED",
    "ماهوتاس_فيتوريس_كلي_بوربل": "mahotas.features_cli.PURPLE",
    "ماهوتاس_فيتوريس_كلي_يلو": "mahotas.features_cli.YELLOW",
}

IMPORT_MODULES = ['mahotas', 'mahotas.bbox', 'mahotas.center_of_mass', 'mahotas.colors', 'mahotas.convolve', 'mahotas.demos', 'mahotas.demos.morphology', 'mahotas.distance', 'mahotas.edge', 'mahotas.euler', 'mahotas.features.lbp', 'mahotas.features.moments', 'mahotas.features.shape', 'mahotas.features.surf', 'mahotas.features.tas', 'mahotas.features.texture', 'mahotas.features.zernike', 'mahotas.features_cli', 'mahotas.histogram', 'mahotas.interpolate', 'mahotas.io', 'mahotas.io.pil', 'mahotas.labeled', 'mahotas.morph', 'mahotas.polygon', 'mahotas.resize', 'mahotas.segmentation', 'mahotas.stretch', 'mahotas.thin', 'mahotas.thresholding']
IMPORT_CHECK = r"(?<![\w.])(?:mahotas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAHOTAS_HELP = [
    "# mahotas - مكتبة mahotas للغة APL",
]

_MAHOTAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mahotas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAHOTAS_CONSTS:
        return MAHOTAS_CONSTS[word]
    if word in MAHOTAS_FUNCS:
        return MAHOTAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAHOTAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAHOTAS_TOKEN.sub(_mahotas_replace, text)
