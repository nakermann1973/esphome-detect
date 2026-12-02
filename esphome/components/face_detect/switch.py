import esphome.codegen as cg
from esphome.components import switch
import esphome.config_validation as cv
from esphome.const import (
    CONF_ID,
    DEVICE_CLASS_SWITCH,
    ENTITY_CATEGORY_CONFIG,
)
from esphome.types import ConfigType

from . import CONF_ENABLED, CONF_FACE_DETECT_ID, FaceDetect, face_detect_ns

DEPENDENCIES = ["face_detect"]

FaceDetectSwitch = face_detect_ns.class_(
    "FaceDetectSwitch", switch.Switch, cg.Parented.template(FaceDetect)
)

CONFIG_SCHEMA = cv.Schema(
    {
        cv.GenerateID(CONF_ID): cv.declare_id(cg.EntityBase),
        cv.GenerateID(CONF_FACE_DETECT_ID): cv.use_id(FaceDetect),
        cv.Optional(CONF_ENABLED): switch.switch_schema(
            FaceDetectSwitch,
            device_class=DEVICE_CLASS_SWITCH,
            entity_category=ENTITY_CATEGORY_CONFIG,
            default_restore_mode="DISABLED",
            icon="mdi:face-recognition",
        ),
    }
)


async def to_code(config: ConfigType) -> None:
    hub = await cg.get_variable(config[CONF_FACE_DETECT_ID])
    if enabled_config := config.get(CONF_ENABLED):
        sw = await switch.new_switch(enabled_config)
        await cg.register_parented(sw, hub)
        cg.add(hub.set_enabled_switch(sw))
