Last updated: 2026-12-04

# مكتبة fastapi_mcp للغة APL

مكتبة fastapi_mcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_mcp`.

## التثبيت

```
عمار مكتبة تحميل fastapi_mcp
```

أو من داخل مشروعك:

```apl
استورد fastapi_mcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_mcp`، فلازم تكون متسطبة:

```
pip install fastapi-mcp
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستابي_مكب_أنواع_HTTP_ريكويست_معلومات` | `fastapi_mcp.types.HTTPRequestInfo` | دالة |
| `فاستابي_مكب_أنواع_O_اوث_ميتاداتا` | `fastapi_mcp.types.OAuthMetadata` | دالة |
| `فاستابي_مكب_أنواع_O_اوث_ميتاداتا_فاليدات_نون_يمبتي_ليستس` | `fastapi_mcp.types.OAuthMetadata.validate_non_empty_lists` | دالة |
| `فاستابي_مكب_أنواع_O_اوث_ميتاداتا_فاليدات_يندبوينتس_فور_جرانت_أنواع` | `fastapi_mcp.types.OAuthMetadata.validate_endpoints_for_grant_types` | دالة |
| `فاستابي_مكب_أنواع_O_اوث_ميتاداتا_موديل_فرّغ` | `fastapi_mcp.types.OAuthMetadata.model_dump` | دالة |
| `فاستابي_مكب_أنواع_أساس_نوع` | `fastapi_mcp.types.BaseType` | دالة |
| `فاستابي_مكب_أنواع_اوث_إعداد` | `fastapi_mcp.types.AuthConfig` | دالة |
| `فاستابي_مكب_أنواع_اوث_إعداد_فاليدات_ريكويريد_فيلدس` | `fastapi_mcp.types.AuthConfig.validate_required_fields` | دالة |
| `فاستابي_مكب_أنواع_كلينت_ريجيستراتيون_ريسبونس` | `fastapi_mcp.types.ClientRegistrationResponse` | دالة |
| `فاستابي_مكب_أنواع_كلينت_ريجيستراتيون_ريكويست` | `fastapi_mcp.types.ClientRegistrationRequest` | دالة |
| `فاستابي_مكب_اوث_بروكسي_سيتوب_وث_اوثوريز_بروكسي` | `fastapi_mcp.auth.proxy.setup_oauth_authorize_proxy` | دالة |
| `فاستابي_مكب_اوث_بروكسي_سيتوب_وث_فاك_ديناميك_ريجيستير_يندبوينت` | `fastapi_mcp.auth.proxy.setup_oauth_fake_dynamic_register_endpoint` | دالة |
| `فاستابي_مكب_اوث_بروكسي_سيتوب_وث_كوستوم_ميتاداتا` | `fastapi_mcp.auth.proxy.setup_oauth_custom_metadata` | دالة |
| `فاستابي_مكب_اوث_بروكسي_سيتوب_وث_ميتاداتا_بروكسي` | `fastapi_mcp.auth.proxy.setup_oauth_metadata_proxy` | دالة |
| `فاستابي_مكب_ترانسبورت_س_فاست_ابي_س_ترانسبورت` | `fastapi_mcp.transport.sse.FastApiSseTransport` | دالة |
| `فاستابي_مكب_ترانسبورت_س_فاست_ابي_س_ترانسبورت_هاندل_فاستابي_بوست_ميساج` | `fastapi_mcp.transport.sse.FastApiSseTransport.handle_fastapi_post_message` | دالة |
| `فاستابي_مكب_ترانسبورت_هتب_فاست_ابي_هتب_سيسيون_ماناجير` | `fastapi_mcp.transport.http.FastApiHttpSessionManager` | دالة |
| `فاستابي_مكب_ترانسبورت_هتب_فاست_ابي_هتب_سيسيون_ماناجير_شوتدون` | `fastapi_mcp.transport.http.FastApiHttpSessionManager.shutdown` | دالة |
| `فاستابي_مكب_ترانسبورت_هتب_فاست_ابي_هتب_سيسيون_ماناجير_هاندل_فاستابي_ريكويست` | `fastapi_mcp.transport.http.FastApiHttpSessionManager.handle_fastapi_request` | دالة |
| `فاستابي_مكب_سيرفير_فاست_ابي_MCP` | `fastapi_mcp.server.FastApiMCP` | دالة |
| `فاستابي_مكب_سيرفير_فاست_ابي_MCP_سيتوب_سيرفير` | `fastapi_mcp.server.FastApiMCP.setup_server` | دالة |
| `فاستابي_مكب_سيرفير_فاست_ابي_MCP_ماونت` | `fastapi_mcp.server.FastApiMCP.mount` | دالة |
| `فاستابي_مكب_سيرفير_فاست_ابي_MCP_ماونت_س` | `fastapi_mcp.server.FastApiMCP.mount_sse` | دالة |
| `فاستابي_مكب_سيرفير_فاست_ابي_MCP_ماونت_هتب` | `fastapi_mcp.server.FastApiMCP.mount_http` | دالة |
| `فاستابي_مكب_وبينابي_كونفيرت_كونفيرت_وبينابي_إلى_مكب_تولس` | `fastapi_mcp.openapi.convert.convert_openapi_to_mcp_tools` | دالة |
| `فاستابي_مكب_وبينابي_وتيلس_جلب_سينجل_بارام_نوع_فروم_ستشيما` | `fastapi_mcp.openapi.utils.get_single_param_type_from_schema` | دالة |
| `فاستابي_مكب_وبينابي_وتيلس_جينيرات_يكسامبل_فروم_ستشيما` | `fastapi_mcp.openapi.utils.generate_example_from_schema` | دالة |
| `فاستابي_مكب_وبينابي_وتيلس_ريسولف_ستشيما_ريفيرينسيس` | `fastapi_mcp.openapi.utils.resolve_schema_references` | دالة |
| `فاستابي_مكب_وبينابي_وتيلس_كلين_ستشيما_فور_ديسبلي` | `fastapi_mcp.openapi.utils.clean_schema_for_display` | دالة |
