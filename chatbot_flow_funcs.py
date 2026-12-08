"""مولّد تلقائياً — مكتبة chatbot_flow لـ APL.

مكتبة chatbot_flow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chatbot_flow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHATBOT_FLOW_FUNCS = {
    "تشاتبوت_فلو_فلو_ماناجير_فلو_ماناجير": "chatbot_flow.flow_manager.FlowManager",
    "تشاتبوت_فلو_فلو_ماناجير_فلو_ماناجير_حالة_يكسيستس": "chatbot_flow.flow_manager.FlowManager.state_exists",
    "تشاتبوت_فلو_فلو_ماناجير_فلو_ماناجير_ديتيرمين_ترانسيتيون": "chatbot_flow.flow_manager.FlowManager.determine_transition",
    "تشاتبوت_فلو_فلو_ماناجير_فلو_ماناجير_ريجيستير_هوك": "chatbot_flow.flow_manager.FlowManager.register_hook",
    "تشاتبوت_فلو_فلو_ماناجير_فلو_ماناجير_فاليدات_فلو": "chatbot_flow.flow_manager.FlowManager.validate_flow",
    "تشاتبوت_فلو_كور_تشاتبوت": "chatbot_flow.core.Chatbot",
    "تشاتبوت_فلو_كور_تشاتبوت_بروسيس_ميساج": "chatbot_flow.core.Chatbot.process_message",
    "تشاتبوت_فلو_كور_تشاتبوت_حمّل_حالة": "chatbot_flow.core.Chatbot.load_state",
    "تشاتبوت_فلو_كور_تشاتبوت_ريجيستير_هوك": "chatbot_flow.core.Chatbot.register_hook",
    "تشاتبوت_فلو_كور_تشاتبوت_ريسيت": "chatbot_flow.core.Chatbot.reset",
    "تشاتبوت_فلو_كور_تشاتبوت_ساف_حالة": "chatbot_flow.core.Chatbot.save_state",
    "تشاتبوت_فلو_وتيلس_إنشاء_سيمبل_فلو": "chatbot_flow.utils.create_simple_flow",
    "تشاتبوت_فلو_وتيلس_حمّل_فلو_فروم_ملف": "chatbot_flow.utils.load_flow_from_file",
    "تشاتبوت_فلو_وتيلس_ساف_فلو_إلى_ملف": "chatbot_flow.utils.save_flow_to_file",
    "تشاتبوت_فلو_وتيلس_يكستراكت_ينتيتيس": "chatbot_flow.utils.extract_entities",
    "تشاتبوت_فلو_يكسيبتيونس_فلو_خطأ": "chatbot_flow.exceptions.FlowError",
    "تشاتبوت_فلو_يكسيبتيونس_فلو_فاليداتيون_خطأ": "chatbot_flow.exceptions.FlowValidationError",
    "تشاتبوت_فلو_يكسيبتيونس_ينفاليد_ترانسيتيون_خطأ": "chatbot_flow.exceptions.InvalidTransitionError",
    "تشاتبوت_فلو_يكسيبتيونس_ينفاليد_حالة_خطأ": "chatbot_flow.exceptions.InvalidStateError",
}

CHATBOT_FLOW_CONSTS = {
}

IMPORT_MODULES = ['chatbot_flow', 'chatbot_flow.core', 'chatbot_flow.exceptions', 'chatbot_flow.flow_manager', 'chatbot_flow.utils']
IMPORT_CHECK = r"(?<![\w.])(?:chatbot_flow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHATBOT_FLOW_HELP = [
    "# chatbot_flow - مكتبة chatbot_flow للغة APL",
]

_CHATBOT_FLOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chatbot_flow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHATBOT_FLOW_CONSTS:
        return CHATBOT_FLOW_CONSTS[word]
    if word in CHATBOT_FLOW_FUNCS:
        return CHATBOT_FLOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHATBOT_FLOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHATBOT_FLOW_TOKEN.sub(_chatbot_flow_replace, text)
