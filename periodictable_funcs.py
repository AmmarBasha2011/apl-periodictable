"""مولّد تلقائياً — مكتبة periodictable لـ APL.

الجدول الدوري للعناصر.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية periodictable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERIODICTABLE_FUNCS = {
    "جدول_دوري_اكتيفاتيون_اكتيفاتيون_نتيجة": "periodictable.activation.ActivationResult",
    "جدول_دوري_اكتيفاتيون_اكتيفاتيون_ينفيرونمينت": "periodictable.activation.ActivationEnvironment",
    "جدول_دوري_اكتيفاتيون_اكتيفيتي": "periodictable.activation.activity",
    "جدول_دوري_اكتيفاتيون_تابل_ابوندانك": "periodictable.activation.table_abundance",
    "جدول_دوري_اكتيفاتيون_جد_روت": "periodictable.activation.find_root",
    "جدول_دوري_اكتيفاتيون_ديمو": "periodictable.activation.demo",
    "جدول_دوري_اكتيفاتيون_عينة": "periodictable.activation.Sample",
    "جدول_دوري_اكتيفاتيون_عينة_ديكي_وقت": "periodictable.activation.Sample.decay_time",
    "جدول_دوري_اكتيفاتيون_عينة_شو_تابل": "periodictable.activation.Sample.show_table",
    "جدول_دوري_اكتيفاتيون_عينة_كالكولات_اكتيفاتيون": "periodictable.activation.Sample.calculate_activation",
    "جدول_دوري_اكتيفاتيون_مرتب_اكتيفيتي": "periodictable.activation.sorted_activity",
    "جدول_دوري_اكتيفاتيون_ياي1987_يسوتوبيك_ابوندانك": "periodictable.activation.IAEA1987_isotopic_abundance",
    "جدول_دوري_اكتيفاتيون_ينيت": "periodictable.activation.init",
    "جدول_دوري_بلوت_تابل_بلوت": "periodictable.plot.table_plot",
    "جدول_دوري_بيانات_فيليس": "periodictable.data_files",
    "جدول_دوري_فاستا_D_2_وماتش": "periodictable.fasta.D2Omatch",
    "جدول_دوري_فاستا_اقرأ_فاستا": "periodictable.fasta.read_fasta",
    "جدول_دوري_فاستا_تسلسل": "periodictable.fasta.Sequence",
    "جدول_دوري_فاستا_تسلسل_حمّل": "periodictable.fasta.Sequence.load",
    "جدول_دوري_فاستا_تسلسل_لودال": "periodictable.fasta.Sequence.loadall",
    "جدول_دوري_فاستا_تيست": "periodictable.fasta.test",
    "جدول_دوري_فاستا_فاستا_تابل": "periodictable.fasta.fasta_table",
    "جدول_دوري_فاستا_موليكول": "periodictable.fasta.Molecule",
    "جدول_دوري_فاستا_موليكول_D_2_وسلد": "periodictable.fasta.Molecule.D2Osld",
    "جدول_دوري_فاستا_يسوتوب_سوبستيتوتيون": "periodictable.fasta.isotope_substitution",
    "جدول_دوري_فورمولاس_بارس_فورمولا": "periodictable.formulas.parse_formula",
    "جدول_دوري_فورمولاس_بريتي": "periodictable.formulas.pretty",
    "جدول_دوري_فورمولاس_ديمو": "periodictable.formulas.demo",
    "جدول_دوري_فورمولاس_عدد_يليمينتس": "periodictable.formulas.count_elements",
    "جدول_دوري_فورمولاس_فروم_سوبسكريبت": "periodictable.formulas.from_subscript",
    "جدول_دوري_فورمولاس_فورمولا": "periodictable.formulas.Formula",
    "جدول_دوري_فورمولاس_فورمولا_2": "periodictable.formulas.formula",
    "جدول_دوري_فورمولاس_فورمولا_تشانج_تابل": "periodictable.formulas.Formula.change_table",
    "جدول_دوري_فورمولاس_فورمولا_جرامار": "periodictable.formulas.formula_grammar",
    "جدول_دوري_فورمولاس_فورمولا_ريبلاك": "periodictable.formulas.Formula.replace",
    "جدول_دوري_فورمولاس_فورمولا_طبيعي_ماس_راتيو": "periodictable.formulas.Formula.natural_mass_ratio",
    "جدول_دوري_فورمولاس_فورمولا_فولوم": "periodictable.formulas.Formula.volume",
    "جدول_دوري_فورمولاس_فورمولا_كسري_سلد": "periodictable.formulas.Formula.xray_sld",
    "جدول_دوري_فورمولاس_فورمولا_نيوترون_سلد": "periodictable.formulas.Formula.neutron_sld",
    "جدول_دوري_فورمولاس_ميكس_حسب_فولوم": "periodictable.formulas.mix_by_volume",
    "جدول_دوري_فورمولاس_ميكس_حسب_ويغت": "periodictable.formulas.mix_by_weight",
    "جدول_دوري_فورمولاس_ونيكود_سوبسكريبت": "periodictable.formulas.unicode_subscript",
    "جدول_دوري_فورمولاس_ونيكود_سوبيرسكريبت": "periodictable.formulas.unicode_superscript",
    "جدول_دوري_كروميرمان_جلب_C_مفورمولا": "periodictable.cromermann.getCMformula",
    "جدول_دوري_كروميرمان_فكسرياتستول": "periodictable.cromermann.fxrayatstol",
    "جدول_دوري_كروميرمان_فكسرياتق": "periodictable.cromermann.fxrayatq",
    "جدول_دوري_كروميرمان_كرومير_مان_فورمولا": "periodictable.cromermann.CromerMannFormula",
    "جدول_دوري_كروميرمان_كرومير_مان_فورمولا_اتستول": "periodictable.cromermann.CromerMannFormula.atstol",
    "جدول_دوري_كريستال_ستروكتور_ينيت": "periodictable.crystal_structure.init",
    "جدول_دوري_كسف_بلوت_كسف": "periodictable.xsf.plot_xsf",
    "جدول_دوري_كسف_بيتا": "periodictable.xsf.beta",
    "جدول_دوري_كسف_سلد_تابل": "periodictable.xsf.sld_table",
    "جدول_دوري_كسف_فرق": "periodictable.xsf.delta",
    "جدول_دوري_كسف_فهرس_من_ريفراكتيون": "periodictable.xsf.index_of_refraction",
    "جدول_دوري_كسف_كسري": "periodictable.xsf.Xray",
    "جدول_دوري_كسف_كسري_سكاتيرينج_فاكتورس": "periodictable.xsf.Xray.scattering_factors",
    "جدول_دوري_كسف_كسري_سلد": "periodictable.xsf.Xray.sld",
    "جدول_دوري_كسف_كسري_سلد_2": "periodictable.xsf.xray_sld",
    "جدول_دوري_كسف_كسري_سلد_فروم_اتومس": "periodictable.xsf.xray_sld_from_atoms",
    "جدول_دوري_كسف_كسري_ف_0": "periodictable.xsf.Xray.f0",
    "جدول_دوري_كسف_كسري_وافيلينجث": "periodictable.xsf.xray_wavelength",
    "جدول_دوري_كسف_كسري_ينيرجي": "periodictable.xsf.xray_energy",
    "جدول_دوري_كسف_ميرور_ريفليكتيفيتي": "periodictable.xsf.mirror_reflectivity",
    "جدول_دوري_كسف_يميسيون_تابل": "periodictable.xsf.emission_table",
    "جدول_دوري_كسف_ينيت": "periodictable.xsf.init",
    "جدول_دوري_كسف_ينيت_سبيكترال_أسطر": "periodictable.xsf.init_spectral_lines",
    "جدول_دوري_كور_افتراضي_تابل": "periodictable.core.default_table",
    "جدول_دوري_كور_بيريوديك_تابل": "periodictable.core.PeriodicTable",
    "جدول_دوري_كور_بيريوديك_تابل_اسم": "periodictable.core.PeriodicTable.name",
    "جدول_دوري_كور_بيريوديك_تابل_سيمبول": "periodictable.core.PeriodicTable.symbol",
    "جدول_دوري_كور_بيريوديك_تابل_قائمة": "periodictable.core.PeriodicTable.list",
    "جدول_دوري_كور_بيريوديك_تابل_يسوتوب": "periodictable.core.PeriodicTable.isotope",
    "جدول_دوري_كور_تشانج_تابل": "periodictable.core.change_table",
    "جدول_دوري_كور_جلب_بيانات_مسار": "periodictable.core.get_data_path",
    "جدول_دوري_كور_ديفين_يليمينتس": "periodictable.core.define_elements",
    "جدول_دوري_كور_ديليد_حمّل": "periodictable.core.delayed_load",
    "جدول_دوري_كور_يساتوم": "periodictable.core.isatom",
    "جدول_دوري_كور_يسوتوب": "periodictable.core.Isotope",
    "جدول_دوري_كور_يسيسوتوب": "periodictable.core.isisotope",
    "جدول_دوري_كور_يسيليمينت": "periodictable.core.iselement",
    "جدول_دوري_كور_يسيون": "periodictable.core.ision",
    "جدول_دوري_كور_يليمينت": "periodictable.core.Element",
    "جدول_دوري_كور_يليمينت_أضف_يسوتوب": "periodictable.core.Element.add_isotope",
    "جدول_دوري_كور_يون": "periodictable.core.Ion",
    "جدول_دوري_كور_يون_ضبط": "periodictable.core.IonSet",
    "جدول_دوري_كوفالينت_راديوس_ينيت": "periodictable.covalent_radius.init",
    "جدول_دوري_ماجنيتيك_ف_فورمفاكتور_0": "periodictable.magnetic_ff.formfactor_0",
    "جدول_دوري_ماجنيتيك_ف_فورمفاكتور_ن": "periodictable.magnetic_ff.formfactor_n",
    "جدول_دوري_ماجنيتيك_ف_ماجنيتيك_فورم_عامل": "periodictable.magnetic_ff.MagneticFormFactor",
    "جدول_دوري_ماجنيتيك_ف_ماجنيتيك_فورم_عامل_J_Q": "periodictable.magnetic_ff.MagneticFormFactor.J_Q",
    "جدول_دوري_ماجنيتيك_ف_ماجنيتيك_فورم_عامل_M_Q": "periodictable.magnetic_ff.MagneticFormFactor.M_Q",
    "جدول_دوري_ماجنيتيك_ف_ماجنيتيك_فورم_عامل_ج_2_Q": "periodictable.magnetic_ff.MagneticFormFactor.j2_Q",
    "جدول_دوري_ماجنيتيك_ف_ماجنيتيك_فورم_عامل_ج_4_Q": "periodictable.magnetic_ff.MagneticFormFactor.j4_Q",
    "جدول_دوري_ماجنيتيك_ف_ماجنيتيك_فورم_عامل_ج_6_Q": "periodictable.magnetic_ff.MagneticFormFactor.j6_Q",
    "جدول_دوري_ماجنيتيك_ف_ينيت": "periodictable.magnetic_ff.init",
    "جدول_دوري_ماس_2001_ينيت": "periodictable.mass_2001.init",
    "جدول_دوري_نسف_D2O_سلد": "periodictable.nsf.D2O_sld",
    "جدول_دوري_نسف_D2O_طابق": "periodictable.nsf.D2O_match",
    "جدول_دوري_نسف_إجمالي_كومباريسون_تابل": "periodictable.nsf.total_comparison_table",
    "جدول_دوري_نسف_ابسوربتيون_كومباريسون_تابل": "periodictable.nsf.absorption_comparison_table",
    "جدول_دوري_نسف_ب_بم_بك_كومباريسون_تابل": "periodictable.nsf.bp_bm_bc_comparison_table",
    "جدول_دوري_نسف_ب_بم_بي_كومباريسون_تابل": "periodictable.nsf.bp_bm_bi_comparison_table",
    "جدول_دوري_نسف_برينت_سكاتيرينج": "periodictable.nsf.print_scattering",
    "جدول_دوري_نسف_سكاتيرينج_تابل_هتمل": "periodictable.nsf.scattering_table_html",
    "جدول_دوري_نسف_سلد_بلوت": "periodictable.nsf.sld_plot",
    "جدول_دوري_نسف_سلد_تابل": "periodictable.nsf.sld_table",
    "جدول_دوري_نسف_كومبار": "periodictable.nsf.compare",
    "جدول_دوري_نسف_كوهيرينت_كومباريسون_تابل": "periodictable.nsf.coherent_comparison_table",
    "جدول_دوري_نسف_ميكس_قيم": "periodictable.nsf.mix_values",
    "جدول_دوري_نسف_مين": "periodictable.nsf.main",
    "جدول_دوري_نسف_نيوترون": "periodictable.nsf.Neutron",
    "جدول_دوري_نسف_نيوترون_سكاتيرينج": "periodictable.nsf.Neutron.scattering",
    "جدول_دوري_نسف_نيوترون_سكاتيرينج_2": "periodictable.nsf.neutron_scattering",
    "جدول_دوري_نسف_نيوترون_سكاتيرينج_حسب_وافيلينجث": "periodictable.nsf.Neutron.scattering_by_wavelength",
    "جدول_دوري_نسف_نيوترون_سلد": "periodictable.nsf.Neutron.sld",
    "جدول_دوري_نسف_نيوترون_سلد_2": "periodictable.nsf.neutron_sld",
    "جدول_دوري_نسف_نيوترون_سلد_فروم_اتومس": "periodictable.nsf.neutron_sld_from_atoms",
    "جدول_دوري_نسف_نيوترون_كومبوسيت_سلد": "periodictable.nsf.neutron_composite_sld",
    "جدول_دوري_نسف_نيوترون_وافيلينجث": "periodictable.nsf.neutron_wavelength",
    "جدول_دوري_نسف_نيوترون_وافيلينجث_فروم_فيلوسيتي": "periodictable.nsf.neutron_wavelength_from_velocity",
    "جدول_دوري_نسف_نيوترون_يملك_سلد": "periodictable.nsf.Neutron.has_sld",
    "جدول_دوري_نسف_نيوترون_ينيرجي": "periodictable.nsf.neutron_energy",
    "جدول_دوري_نسف_ينكوهيرينت_كومباريسون_تابل": "periodictable.nsf.incoherent_comparison_table",
    "جدول_دوري_نسف_ينيت": "periodictable.nsf.init",
    "جدول_دوري_نسف_ينيرجي_ديبيندينت_تابل": "periodictable.nsf.energy_dependent_table",
    "جدول_دوري_نسف_ينيرجي_ديبيندينت_ينيت": "periodictable.nsf.energy_dependent_init",
    "جدول_دوري_وتيل_بارس_ونسيرتينتي": "periodictable.util.parse_uncertainty",
    "جدول_دوري_وتيل_سيل_فولوم": "periodictable.util.cell_volume",
}

PERIODICTABLE_CONSTS = {
    "جدول_دوري_اكتيفاتيون_LN2": "periodictable.activation.LN2",
    "جدول_دوري_فاستا_D2O_SLD": "periodictable.fasta.D2O_SLD",
    "جدول_دوري_فاستا_H2O_SLD": "periodictable.fasta.H2O_SLD",
    "جدول_دوري_فورمولاس_MASS_فولوم_RE": "periodictable.formulas.MASS_VOLUME_RE",
    "جدول_دوري_فورمولاس_طول_RE": "periodictable.formulas.LENGTH_RE",
    "جدول_دوري_كور_TYPE_تشيكينج": "periodictable.core.TYPE_CHECKING",
    "جدول_دوري_كور_بوبليك_TABLE_NAME": "periodictable.core.PUBLIC_TABLE_NAME",
    "جدول_دوري_نسف_TYPE_تشيكينج": "periodictable.nsf.TYPE_CHECKING",
    "جدول_دوري_نسف_ابسوربتيون_وافيلينجث": "periodictable.nsf.ABSORPTION_WAVELENGTH",
    "جدول_دوري_نسف_فيلوسيتي_عامل": "periodictable.nsf.VELOCITY_FACTOR",
    "جدول_دوري_نسف_ينيرجي_عامل": "periodictable.nsf.ENERGY_FACTOR",
}

IMPORT_MODULES = ['periodictable', 'periodictable.activation', 'periodictable.core', 'periodictable.covalent_radius', 'periodictable.cromermann', 'periodictable.crystal_structure', 'periodictable.density', 'periodictable.fasta', 'periodictable.formulas', 'periodictable.magnetic_ff', 'periodictable.mass', 'periodictable.mass_2001', 'periodictable.nsf', 'periodictable.plot', 'periodictable.util', 'periodictable.xsf']
IMPORT_CHECK = r"(?<![\w.])(?:periodictable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERIODICTABLE_HELP = [
    "# periodictable - الجدول الدوري للعناصر",
]

_PERIODICTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _periodictable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERIODICTABLE_CONSTS:
        return PERIODICTABLE_CONSTS[word]
    if word in PERIODICTABLE_FUNCS:
        return PERIODICTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERIODICTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERIODICTABLE_TOKEN.sub(_periodictable_replace, text)
