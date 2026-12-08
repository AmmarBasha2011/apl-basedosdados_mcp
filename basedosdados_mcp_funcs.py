"""مولّد تلقائياً — مكتبة basedosdados_mcp لـ APL.

مكتبة basedosdados_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية basedosdados_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BASEDOSDADOS_MCP_FUNCS = {
    "باسيدوسدادوس_مكب_جرافقل_كلينت_ماك_جرافقل_ريكويست": "basedosdados_mcp.graphql_client.make_graphql_request",
    "باسيدوسدادوس_مكب_وتيلس_بريبروسيس_سيرتش_كويري": "basedosdados_mcp.utils.preprocess_search_query",
    "باسيدوسدادوس_مكب_وتيلس_رانك_سيرتش_ريسولتس": "basedosdados_mcp.utils.rank_search_results",
    "باسيدوسدادوس_مكب_وتيلس_كالكولات_سيرتش_ريليفانك": "basedosdados_mcp.utils.calculate_search_relevance",
    "باسيدوسدادوس_مكب_وتيلس_كلين_جرافقل_يد": "basedosdados_mcp.utils.clean_graphql_id",
    "باسيدوسدادوس_مكب_وتيلس_نورماليز_بورتوجويس_اكسينتس": "basedosdados_mcp.utils.normalize_portuguese_accents",
}

BASEDOSDADOS_MCP_CONSTS = {
    "باسيدوسدادوس_مكب_إعداد_BASE_URL": "basedosdados_mcp.config.BASE_URL",
    "باسيدوسدادوس_مكب_إعداد_جرافقل_يندبوينت": "basedosdados_mcp.config.GRAPHQL_ENDPOINT",
    "باسيدوسدادوس_مكب_جرافقل_كلينت_TABLE_ديتيلس_QUERY": "basedosdados_mcp.graphql_client.TABLE_DETAILS_QUERY",
    "باسيدوسدادوس_مكب_جرافقل_كلينت_جرافقل_يندبوينت": "basedosdados_mcp.graphql_client.GRAPHQL_ENDPOINT",
    "باسيدوسدادوس_مكب_جرافقل_كلينت_داتاسيت_وفيرفيو_QUERY": "basedosdados_mcp.graphql_client.DATASET_OVERVIEW_QUERY",
    "باسيدوسدادوس_مكب_جرافقل_كلينت_ينهانسيد_سيرتش_QUERY": "basedosdados_mcp.graphql_client.ENHANCED_SEARCH_QUERY",
}

IMPORT_MODULES = ['basedosdados_mcp', 'basedosdados_mcp.config', 'basedosdados_mcp.graphql_client', 'basedosdados_mcp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:basedosdados_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BASEDOSDADOS_MCP_HELP = [
    "# basedosdados_mcp - مكتبة basedosdados_mcp للغة APL",
]

_BASEDOSDADOS_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _basedosdados_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BASEDOSDADOS_MCP_CONSTS:
        return BASEDOSDADOS_MCP_CONSTS[word]
    if word in BASEDOSDADOS_MCP_FUNCS:
        return BASEDOSDADOS_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BASEDOSDADOS_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BASEDOSDADOS_MCP_TOKEN.sub(_basedosdados_mcp_replace, text)
