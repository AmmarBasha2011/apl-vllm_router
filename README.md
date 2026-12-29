Last updated: 2026-12-06

# مكتبة vllm_router للغة APL

مكتبة vllm_router للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vllm_router`.

## التثبيت

```
عمار مكتبة تحميل vllm_router
```

أو من داخل مشروعك:

```apl
استورد vllm_router
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vllm_router`، فلازم تكون متسطبة:

```
pip install vllm-router
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 26، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلم_راوتير_راوتير_ارجس_راوتير_ارجس` | `vllm_router.router_args.RouterArgs` | دالة |
| `فلم_راوتير_راوتير_ارجس_راوتير_ارجس_أضف_كلي_ارجس` | `vllm_router.router_args.RouterArgs.add_cli_args` | دالة |
| `فلم_راوتير_راوتير_ارجس_راوتير_ارجس_فروم_كلي_ارجس` | `vllm_router.router_args.RouterArgs.from_cli_args` | دالة |
| `فلم_راوتير_راوتير_بوليسي_فروم_نص` | `vllm_router.router.policy_from_str` | دالة |
| `فلم_راوتير_راوتير_راوتير` | `vllm_router.router.Router` | دالة |
| `فلم_راوتير_راوتير_راوتير_بدء` | `vllm_router.router.Router.start` | دالة |
| `فلم_راوتير_راوتير_راوتير_فروم_ارجس` | `vllm_router.router.Router.from_args` | دالة |
| `فلم_راوتير_لاونتش_راوتير_بارس_راوتير_ارجس` | `vllm_router.launch_router.parse_router_args` | دالة |
| `فلم_راوتير_لاونتش_راوتير_كوستوم_هيلب_فورماتير` | `vllm_router.launch_router.CustomHelpFormatter` | دالة |
| `فلم_راوتير_لاونتش_راوتير_لاونتش_راوتير` | `vllm_router.launch_router.launch_router` | دالة |
| `فلم_راوتير_لاونتش_راوتير_مين` | `vllm_router.launch_router.main` | دالة |
| `فلم_راوتير_ميني_لب_جلب_سيرفير_معلومات` | `vllm_router.mini_lb.get_server_info` | دالة |
| `فلم_راوتير_ميني_لب_جلب_موديل_معلومات` | `vllm_router.mini_lb.get_model_info` | دالة |
| `فلم_راوتير_ميني_لب_جلب_موديلس` | `vllm_router.mini_lb.get_models` | دالة |
| `فلم_راوتير_ميني_لب_فلوش_ذاكرة_مؤقتة` | `vllm_router.mini_lb.flush_cache` | دالة |
| `فلم_راوتير_ميني_لب_ميب_وراب_يبف_6_ادريس` | `vllm_router.mini_lb.maybe_wrap_ipv6_address` | دالة |
| `فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير` | `vllm_router.mini_lb.MiniLoadBalancer` | دالة |
| `فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_بدء` | `vllm_router.mini_lb.MiniLoadBalancer.start` | دالة |
| `فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات` | `vllm_router.mini_lb.MiniLoadBalancer.generate` | دالة |
| `فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات_تدفق` | `vllm_router.mini_lb.MiniLoadBalancer.generate_stream` | دالة |
| `فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_سيليكت_زوج` | `vllm_router.mini_lb.MiniLoadBalancer.select_pair` | دالة |
| `فلم_راوتير_ميني_لب_هاندل_تشات_كومبليتيون_ريكويست` | `vllm_router.mini_lb.handle_chat_completion_request` | دالة |
| `فلم_راوتير_ميني_لب_هاندل_جينيرات_ريكويست` | `vllm_router.mini_lb.handle_generate_request` | دالة |
| `فلم_راوتير_ميني_لب_هاندل_كومبليتيون_ريكويست` | `vllm_router.mini_lb.handle_completion_request` | دالة |
| `فلم_راوتير_ميني_لب_هيلث_تشيك` | `vllm_router.mini_lb.health_check` | دالة |
| `فلم_راوتير_ميني_لب_هيلث_جينيرات` | `vllm_router.mini_lb.health_generate` | دالة |
| `فلم_راوتير_ميني_لب_يوهتب_تدفق_READ_CHUNK_SIZE` | `vllm_router.mini_lb.AIOHTTP_STREAM_READ_CHUNK_SIZE` | ثابت |
