"""مولّد تلقائياً — مكتبة fastapi_mqtt لـ APL.

مكتبة fastapi_mqtt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_mqtt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_MQTT_FUNCS = {
    "فاستابي_مقت_إعداد_MQTT_إعداد": "fastapi_mqtt.config.MQTTConfig",
    "فاستابي_مقت_فاستمقت_فاست_MQTT": "fastapi_mqtt.fastmqtt.FastMQTT",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_بوبليش": "fastapi_mqtt.fastmqtt.FastMQTT.publish",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_سوبسكريب": "fastapi_mqtt.fastmqtt.FastMQTT.subscribe",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_طابق": "fastapi_mqtt.fastmqtt.FastMQTT.match",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_عند_ديسكونيكت": "fastapi_mqtt.fastmqtt.FastMQTT.on_disconnect",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_عند_سوبسكريب": "fastapi_mqtt.fastmqtt.FastMQTT.on_subscribe",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_عند_كونيكت": "fastapi_mqtt.fastmqtt.FastMQTT.on_connect",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_عند_ميساج": "fastapi_mqtt.fastmqtt.FastMQTT.on_message",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_كونيكتيون": "fastapi_mqtt.fastmqtt.FastMQTT.connection",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_مقت_ستارتوب": "fastapi_mqtt.fastmqtt.FastMQTT.mqtt_startup",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_مقت_شوتدون": "fastapi_mqtt.fastmqtt.FastMQTT.mqtt_shutdown",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_ونسوبسكريب": "fastapi_mqtt.fastmqtt.FastMQTT.unsubscribe",
    "فاستابي_مقت_فاستمقت_فاست_MQTT_ينيت_اب": "fastapi_mqtt.fastmqtt.FastMQTT.init_app",
    "فاستابي_مقت_هاندليرس_MQTT_هاندليرس": "fastapi_mqtt.handlers.MQTTHandlers",
    "فاستابي_مقت_هاندليرس_MQTT_هاندليرس_عند_ديسكونيكت": "fastapi_mqtt.handlers.MQTTHandlers.on_disconnect",
    "فاستابي_مقت_هاندليرس_MQTT_هاندليرس_عند_سوبسكريب": "fastapi_mqtt.handlers.MQTTHandlers.on_subscribe",
    "فاستابي_مقت_هاندليرس_MQTT_هاندليرس_عند_كونيكت": "fastapi_mqtt.handlers.MQTTHandlers.on_connect",
    "فاستابي_مقت_هاندليرس_MQTT_هاندليرس_عند_ميساج": "fastapi_mqtt.handlers.MQTTHandlers.on_message",
}

FASTAPI_MQTT_CONSTS = {
}

IMPORT_MODULES = ['fastapi_mqtt', 'fastapi_mqtt.config', 'fastapi_mqtt.fastmqtt', 'fastapi_mqtt.handlers']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_mqtt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_MQTT_HELP = [
    "# fastapi_mqtt - مكتبة fastapi_mqtt للغة APL",
]

_FASTAPI_MQTT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_mqtt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_MQTT_CONSTS:
        return FASTAPI_MQTT_CONSTS[word]
    if word in FASTAPI_MQTT_FUNCS:
        return FASTAPI_MQTT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_MQTT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_MQTT_TOKEN.sub(_fastapi_mqtt_replace, text)
