"""مولّد تلقائياً — مكتبة vllm_router لـ APL.

مكتبة vllm_router للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vllm_router، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VLLM_ROUTER_FUNCS = {
    "فلم_راوتير_راوتير_ارجس_راوتير_ارجس": "vllm_router.router_args.RouterArgs",
    "فلم_راوتير_راوتير_ارجس_راوتير_ارجس_أضف_كلي_ارجس": "vllm_router.router_args.RouterArgs.add_cli_args",
    "فلم_راوتير_راوتير_ارجس_راوتير_ارجس_فروم_كلي_ارجس": "vllm_router.router_args.RouterArgs.from_cli_args",
    "فلم_راوتير_راوتير_بوليسي_فروم_نص": "vllm_router.router.policy_from_str",
    "فلم_راوتير_راوتير_راوتير": "vllm_router.router.Router",
    "فلم_راوتير_راوتير_راوتير_بدء": "vllm_router.router.Router.start",
    "فلم_راوتير_راوتير_راوتير_فروم_ارجس": "vllm_router.router.Router.from_args",
    "فلم_راوتير_لاونتش_راوتير_بارس_راوتير_ارجس": "vllm_router.launch_router.parse_router_args",
    "فلم_راوتير_لاونتش_راوتير_كوستوم_هيلب_فورماتير": "vllm_router.launch_router.CustomHelpFormatter",
    "فلم_راوتير_لاونتش_راوتير_لاونتش_راوتير": "vllm_router.launch_router.launch_router",
    "فلم_راوتير_لاونتش_راوتير_مين": "vllm_router.launch_router.main",
    "فلم_راوتير_ميني_لب_جلب_سيرفير_معلومات": "vllm_router.mini_lb.get_server_info",
    "فلم_راوتير_ميني_لب_جلب_موديل_معلومات": "vllm_router.mini_lb.get_model_info",
    "فلم_راوتير_ميني_لب_جلب_موديلس": "vllm_router.mini_lb.get_models",
    "فلم_راوتير_ميني_لب_فلوش_ذاكرة_مؤقتة": "vllm_router.mini_lb.flush_cache",
    "فلم_راوتير_ميني_لب_ميب_وراب_يبف_6_ادريس": "vllm_router.mini_lb.maybe_wrap_ipv6_address",
    "فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير": "vllm_router.mini_lb.MiniLoadBalancer",
    "فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_بدء": "vllm_router.mini_lb.MiniLoadBalancer.start",
    "فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات": "vllm_router.mini_lb.MiniLoadBalancer.generate",
    "فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات_تدفق": "vllm_router.mini_lb.MiniLoadBalancer.generate_stream",
    "فلم_راوتير_ميني_لب_ميني_حمّل_بالانسير_سيليكت_زوج": "vllm_router.mini_lb.MiniLoadBalancer.select_pair",
    "فلم_راوتير_ميني_لب_هاندل_تشات_كومبليتيون_ريكويست": "vllm_router.mini_lb.handle_chat_completion_request",
    "فلم_راوتير_ميني_لب_هاندل_جينيرات_ريكويست": "vllm_router.mini_lb.handle_generate_request",
    "فلم_راوتير_ميني_لب_هاندل_كومبليتيون_ريكويست": "vllm_router.mini_lb.handle_completion_request",
    "فلم_راوتير_ميني_لب_هيلث_تشيك": "vllm_router.mini_lb.health_check",
    "فلم_راوتير_ميني_لب_هيلث_جينيرات": "vllm_router.mini_lb.health_generate",
}

VLLM_ROUTER_CONSTS = {
    "فلم_راوتير_ميني_لب_يوهتب_تدفق_READ_CHUNK_SIZE": "vllm_router.mini_lb.AIOHTTP_STREAM_READ_CHUNK_SIZE",
}

IMPORT_MODULES = ['vllm_router', 'vllm_router.launch_router', 'vllm_router.mini_lb', 'vllm_router.router', 'vllm_router.router_args']
IMPORT_CHECK = r"(?<![\w.])(?:vllm_router)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VLLM_ROUTER_HELP = [
    "# vllm_router - مكتبة vllm_router للغة APL",
]

_VLLM_ROUTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vllm_router_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VLLM_ROUTER_CONSTS:
        return VLLM_ROUTER_CONSTS[word]
    if word in VLLM_ROUTER_FUNCS:
        return VLLM_ROUTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VLLM_ROUTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VLLM_ROUTER_TOKEN.sub(_vllm_router_replace, text)
