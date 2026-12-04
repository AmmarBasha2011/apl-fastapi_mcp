"""مولّد تلقائياً — مكتبة fastapi_mcp لـ APL.

مكتبة fastapi_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_MCP_FUNCS = {
    "فاستابي_مكب_أنواع_HTTP_ريكويست_معلومات": "fastapi_mcp.types.HTTPRequestInfo",
    "فاستابي_مكب_أنواع_O_اوث_ميتاداتا": "fastapi_mcp.types.OAuthMetadata",
    "فاستابي_مكب_أنواع_O_اوث_ميتاداتا_فاليدات_نون_يمبتي_ليستس": "fastapi_mcp.types.OAuthMetadata.validate_non_empty_lists",
    "فاستابي_مكب_أنواع_O_اوث_ميتاداتا_فاليدات_يندبوينتس_فور_جرانت_أنواع": "fastapi_mcp.types.OAuthMetadata.validate_endpoints_for_grant_types",
    "فاستابي_مكب_أنواع_O_اوث_ميتاداتا_موديل_فرّغ": "fastapi_mcp.types.OAuthMetadata.model_dump",
    "فاستابي_مكب_أنواع_أساس_نوع": "fastapi_mcp.types.BaseType",
    "فاستابي_مكب_أنواع_اوث_إعداد": "fastapi_mcp.types.AuthConfig",
    "فاستابي_مكب_أنواع_اوث_إعداد_فاليدات_ريكويريد_فيلدس": "fastapi_mcp.types.AuthConfig.validate_required_fields",
    "فاستابي_مكب_أنواع_كلينت_ريجيستراتيون_ريسبونس": "fastapi_mcp.types.ClientRegistrationResponse",
    "فاستابي_مكب_أنواع_كلينت_ريجيستراتيون_ريكويست": "fastapi_mcp.types.ClientRegistrationRequest",
    "فاستابي_مكب_اوث_بروكسي_سيتوب_وث_اوثوريز_بروكسي": "fastapi_mcp.auth.proxy.setup_oauth_authorize_proxy",
    "فاستابي_مكب_اوث_بروكسي_سيتوب_وث_فاك_ديناميك_ريجيستير_يندبوينت": "fastapi_mcp.auth.proxy.setup_oauth_fake_dynamic_register_endpoint",
    "فاستابي_مكب_اوث_بروكسي_سيتوب_وث_كوستوم_ميتاداتا": "fastapi_mcp.auth.proxy.setup_oauth_custom_metadata",
    "فاستابي_مكب_اوث_بروكسي_سيتوب_وث_ميتاداتا_بروكسي": "fastapi_mcp.auth.proxy.setup_oauth_metadata_proxy",
    "فاستابي_مكب_ترانسبورت_س_فاست_ابي_س_ترانسبورت": "fastapi_mcp.transport.sse.FastApiSseTransport",
    "فاستابي_مكب_ترانسبورت_س_فاست_ابي_س_ترانسبورت_هاندل_فاستابي_بوست_ميساج": "fastapi_mcp.transport.sse.FastApiSseTransport.handle_fastapi_post_message",
    "فاستابي_مكب_ترانسبورت_هتب_فاست_ابي_هتب_سيسيون_ماناجير": "fastapi_mcp.transport.http.FastApiHttpSessionManager",
    "فاستابي_مكب_ترانسبورت_هتب_فاست_ابي_هتب_سيسيون_ماناجير_شوتدون": "fastapi_mcp.transport.http.FastApiHttpSessionManager.shutdown",
    "فاستابي_مكب_ترانسبورت_هتب_فاست_ابي_هتب_سيسيون_ماناجير_هاندل_فاستابي_ريكويست": "fastapi_mcp.transport.http.FastApiHttpSessionManager.handle_fastapi_request",
    "فاستابي_مكب_سيرفير_فاست_ابي_MCP": "fastapi_mcp.server.FastApiMCP",
    "فاستابي_مكب_سيرفير_فاست_ابي_MCP_سيتوب_سيرفير": "fastapi_mcp.server.FastApiMCP.setup_server",
    "فاستابي_مكب_سيرفير_فاست_ابي_MCP_ماونت": "fastapi_mcp.server.FastApiMCP.mount",
    "فاستابي_مكب_سيرفير_فاست_ابي_MCP_ماونت_س": "fastapi_mcp.server.FastApiMCP.mount_sse",
    "فاستابي_مكب_سيرفير_فاست_ابي_MCP_ماونت_هتب": "fastapi_mcp.server.FastApiMCP.mount_http",
    "فاستابي_مكب_وبينابي_كونفيرت_كونفيرت_وبينابي_إلى_مكب_تولس": "fastapi_mcp.openapi.convert.convert_openapi_to_mcp_tools",
    "فاستابي_مكب_وبينابي_وتيلس_جلب_سينجل_بارام_نوع_فروم_ستشيما": "fastapi_mcp.openapi.utils.get_single_param_type_from_schema",
    "فاستابي_مكب_وبينابي_وتيلس_جينيرات_يكسامبل_فروم_ستشيما": "fastapi_mcp.openapi.utils.generate_example_from_schema",
    "فاستابي_مكب_وبينابي_وتيلس_ريسولف_ستشيما_ريفيرينسيس": "fastapi_mcp.openapi.utils.resolve_schema_references",
    "فاستابي_مكب_وبينابي_وتيلس_كلين_ستشيما_فور_ديسبلي": "fastapi_mcp.openapi.utils.clean_schema_for_display",
}

FASTAPI_MCP_CONSTS = {
}

IMPORT_MODULES = ['fastapi_mcp', 'fastapi_mcp.auth.proxy', 'fastapi_mcp.openapi.convert', 'fastapi_mcp.openapi.utils', 'fastapi_mcp.server', 'fastapi_mcp.transport.http', 'fastapi_mcp.transport.sse', 'fastapi_mcp.types']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_MCP_HELP = [
    "# fastapi_mcp - مكتبة fastapi_mcp للغة APL",
]

_FASTAPI_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_MCP_CONSTS:
        return FASTAPI_MCP_CONSTS[word]
    if word in FASTAPI_MCP_FUNCS:
        return FASTAPI_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_MCP_TOKEN.sub(_fastapi_mcp_replace, text)
