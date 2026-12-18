"""Atlantic Cozytouch capabilility mapping."""

from homeassistant.const import UnitOfEnergy, UnitOfPressure

from .const import CozytouchCapabilityVariableType
from .model import CozytouchDeviceType


def get_capability_infos(modelInfos: dict, capabilityId: int, capabilityValue: str):  # noqa: C901
    """Get capabilities for a device."""
    modelId = modelInfos["modelId"]

    capability = {"modelId": modelId, "capabilityId": capabilityId}

    if (
        capabilityId in (1, 2, 7, 8)
        and capabilityId in modelInfos["HVACModesCapabilityId"]
    ):
        # Default Ids
        capability["targetCapabilityId"] = 40
        capability["lowestValueCapabilityId"] = 160
        capability["highestValueCapabilityId"] = 161

        if modelInfos.get("currentTemperatureAvailable", True):
            capability["currentValueCapabilityId"] = 117

        if modelInfos["type"] == CozytouchDeviceType.GAZ_BOILER:
            capability["name"] = "central_heating"
            capability["icon"] = "mdi:radiator"
            capability["progCapabilityId"] = 184
            capability["progOverrideCapabilityId"] = 157
            capability["progOverrideTotalTimeCapabilityId"] = 158
            capability["progOverrideTimeCapabilityId"] = 159
        elif modelInfos["type"] == CozytouchDeviceType.TOWEL_RACK:
            capability["name"] = "heat"
            capability["icon"] = "mdi:heating-coil"
            capability["progCapabilityId"] = 184
            capability["progOverrideCapabilityId"] = 157
            capability["progOverrideTotalTimeCapabilityId"] = 158
            capability["progOverrideTimeCapabilityId"] = 159
        elif modelInfos["type"] == CozytouchDeviceType.AC:
            capability["name"] = "air_conditioner"
            capability["icon"] = "mdi:air-conditioner"
            capability["targetCoolCapabilityId"] = 177
            capability["lowestCoolValueCapabilityId"] = 162
            capability["highestCoolValueCapabilityId"] = 163
            capability["activityCapabilityId"] = 100506
            capability["ecoCapabilityId"] = 100507
            capability["boostCapabilityId"] = 100505
        elif modelInfos["type"] == CozytouchDeviceType.HEAT_PUMP:
            if capabilityId in (1, 7):
                capability["name"] = "heat_pump_z1"
                capability["targetCapabilityId"] = 17
                if modelInfos.get("currentTemperatureAvailableZ1", True):
                    capability["currentValueCapabilityId"] = 117
                else:
                    capability["currentValueCapabilityId"] = None
            else:
                capability["name"] = "heat_pump_z2"
                capability["targetCapabilityId"] = 18
                if modelInfos.get("currentTemperatureAvailableZ2", True):
                    capability["currentValueCapabilityId"] = 118
                else:
                    capability["currentValueCapabilityId"] = None

            # capability["lowestValueCapabilityId"] = 172
            # capability["highestValueCapabilityId"] = 171
            capability.pop("lowestValueCapabilityId")
            capability.pop("highestValueCapabilityId")
            capability["icon"] = "mdi:heat-pump"
        else:
            capability["name"] = "heat"

        capability["type"] = "climate"
        capability["category"] = "sensor"

        if "fanModes" in modelInfos:
            capability["fanModeCapabilityId"] = 100801

        if modelInfos.get("quietModeAvailable", False):
            capability["quietModeCapabilityId"] = 100802

        if modelInfos.get("overrideModeAvailable", True):
            capability["progCapabilityId"] = 184
            capability["progOverrideCapabilityId"] = 157
            capability["progOverrideTotalTimeCapabilityId"] = 158
            capability["progOverrideTimeCapabilityId"] = 159

        if "swingModes" in modelInfos:
            capability["swingModeCapabilityId"] = 100803
            capability["swingOnCapabilityId"] = 100804

    elif capabilityId == 19:
        capability["name"] = "temperature_setpoint"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 22:
        capability["name"] = "target_temperature_dhw"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"
        capability["lowestValueCapabilityId"] = 160
        capability["highestValueCapabilityId"] = 161

    elif capabilityId == 25:
        capability["name"] = "number_of_starts_ch_pump"
        capability["type"] = "int"
        capability["category"] = "diag"
        capability["icon"] = "mdi:water-pump"

    elif capabilityId == 26:
        capability["name"] = "number_of_starts_dhw_pump"
        capability["type"] = "int"
        capability["category"] = "diag"
        capability["icon"] = "mdi:water-pump"

    elif capabilityId == 28:
        capability["name"] = "number_of_hours_ch_pump"
        capability["type"] = "int"
        capability["category"] = "diag"
        capability["icon"] = "mdi:water-pump"

    elif capabilityId == 29:
        capability["name"] = "number_of_hours_dhw_pump"
        capability["type"] = "int"
        capability["category"] = "diag"
        capability["icon"] = "mdi:water-pump"

    elif capabilityId == 40:
        capability["name"] = "target_temperature"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"
        capability["lowestValueCapabilityId"] = 160
        capability["highestValueCapabilityId"] = 161

    elif capabilityId == 41:
        capability["name"] = "target_temperature_eco_z1"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"
        capability["lowestValueCapabilityId"] = 160
        capability["highestValueCapabilityId"] = 161

    elif capabilityId == 42:
        capability["name"] = "target_temperature_eco_z2"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"
        capability["lowestValueCapabilityId"] = 160
        capability["highestValueCapabilityId"] = 161

    elif capabilityId == 44:
        capability["name"] = "ch_power_consumption"
        capability["type"] = "energy"
        capability["displayed_unit_of_measurement"] = UnitOfEnergy.KILO_WATT_HOUR
        capability["category"] = "sensor"
        capability["icon"] = "mdi:radiator"

    elif capabilityId == 45:
        capability["name"] = "dhw_power_consumption"
        capability["type"] = "energy"
        capability["displayed_unit_of_measurement"] = UnitOfEnergy.KILO_WATT_HOUR
        capability["category"] = "sensor"
        capability["icon"] = "mdi:faucet"

    elif capabilityId == 46:
        capability["name"] = "total_power_consumption"
        capability["type"] = "energy"
        capability["displayed_unit_of_measurement"] = UnitOfEnergy.KILO_WATT_HOUR
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-boiler"

    elif capabilityId in (57, 59):
        capability["name"] = "power_consumption"
        capability["type"] = "energy"
        capability["displayed_unit_of_measurement"] = UnitOfEnergy.KILO_WATT_HOUR
        capability["category"] = "sensor"

    elif capabilityId == 86:
        capability["name"] = "domestic_hot_water"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:faucet"

    elif capabilityId == 87:
        capability["name"] = "heating_mode"
        capability["type"] = "select"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-boiler"
        capability["modelList"] = "HeatingModes"

    elif capabilityId == 88:
        capability["name"] = "model_name"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:tag"

    elif capabilityId in (94, 98):
        capability["name"] = "product_number"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:tag"

    elif capabilityId == 99:
        if modelInfos["type"] == CozytouchDeviceType.WATER_HEATER:
            capability["name"] = "resistance"
            capability["icon"] = "mdi:radiator"
        else:
            capability["name"] = "dhw_pump"
            capability["icon"] = "mdi:faucet"

        capability["type"] = "binary"
        capability["category"] = "sensor"
        # Says "running / not running" rather than "activated", which is what
        # someone looking at the card actually wants to know.
        capability["device_class"] = "running"

    elif capabilityId == 100:
        capability["name"] = "water_pressure"
        capability["type"] = "pressure"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:gauge"
        capability["displayed_unit_of_measurement"] = UnitOfPressure.BAR

    elif capabilityId in (101, 102, 103, 104):
        capability["name"] = "Capability_" + str(capabilityId)
        capability["type"] = "string"
        capability["value_type"] = CozytouchCapabilityVariableType.ARRAY
        capability["category"] = "sensor"

    elif capabilityId == 109:
        capability["name"] = "boiler_water_temperature"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 111:
        capability["name"] = "dhw_temperature"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 116:
        if modelInfos.get("exhaustTemperatureAvailable", True):
            capability["name"] = "exhaust_temperature"
            capability["type"] = "temperature"
            capability["category"] = "sensor"
        else:
            return {}

    elif capabilityId == 117:
        capability["name"] = "thermostat_temperature_z1"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 118:
        capability["name"] = "thermostat_temperature_z2"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 119:
        # Outside temperature is invalid when value is -327.68
        if float(capabilityValue) > -327.68:
            capability["name"] = "outside_temperature"
            capability["type"] = "temperature"
            capability["category"] = "sensor"
        else:
            return {}

    elif capabilityId == 121:
        capability["name"] = "version"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:tag"

    elif capabilityId in (152, 227):
        capability["name"] = "away_mode"
        capability["type"] = "away_mode_switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:airplane"
        capability["value_off"] = "0"
        capability["value_on"] = "1"
        capability["value_pending"] = "2"
        if capabilityId == 152:
            capability["timestampsCapabilityId"] = 222
        elif capabilityId == 227:
            capability["timestampsCapabilityId"] = 226

    elif capabilityId == 153:
        if modelInfos["type"] == CozytouchDeviceType.TOWEL_RACK:
            capability["name"] = "resistance"
            capability["icon"] = "mdi:radiator"
        else:
            capability["name"] = "flame"
            capability["icon"] = "mdi:fire"

        capability["type"] = "binary"
        capability["category"] = "sensor"
        capability["device_class"] = "running"

    elif capabilityId == 154:
        capability["name"] = "zone_1"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:home-floor-1"

    elif capabilityId == 155:
        capability["name"] = "zone_2"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:home-floor-2"

    # elif capabilityId == 157:
    #    # Prog override flag
    #    return {}

    elif capabilityId == 158:
        if modelInfos["type"] == CozytouchDeviceType.TOWEL_RACK:
            capability["name"] = "override_total_time"
        else:
            capability["name"] = "override_total_time_z1"

        capability["type"] = "hours_adjustment_number"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:clock-outline"
        capability["lowest_value"] = 1
        capability["highest_value"] = 24

    elif capabilityId == 159:
        if modelInfos["type"] == CozytouchDeviceType.TOWEL_RACK:
            capability["name"] = "override_remain_time"
        else:
            capability["name"] = "override_remain_time_z1"

        capability["type"] = "time"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:clock-outline"

    elif capabilityId == 160:
        # Target temperature adjustment min limit
        capability["name"] = "temperature_adjustment_min"
        capability["type"] = "temperature"
        capability["category"] = "diag"
        capability["icon"] = "mdi:thermometer-chevron-down"

    elif capabilityId == 161:
        # Target temperature adjustment max limit
        capability["name"] = "temperature_adjustment_max"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "diag"
        capability["icon"] = "mdi:thermometer-chevron-up"
        capability["lowest_value"] = 19
        capability["highest_value"] = 28
        capability["step"] = 0.5

    elif capabilityId == 165:
        capability["name"] = "boost_mode"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-boiler"

        if modelInfos["type"] == CozytouchDeviceType.HEAT_PUMP:
            capability["value_off"] = "false"
            capability["value_on"] = "true"

    elif capabilityId == 169:
        capability["name"] = "radio_signal"
        capability["type"] = "percentage"
        capability["category"] = "diag"
        capability["icon"] = "mdi:radio-tower"

    elif capabilityId == 172:
        capability["name"] = "away_mode_temperature"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"
        capability["lowestValueCapabilityId"] = 160
        capability["highestValueCapabilityId"] = 161

    elif capabilityId == 177:
        if modelInfos["type"] == CozytouchDeviceType.GAZ_BOILER:
            return {}

        capability["name"] = "target_cool_temperature"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"
        capability["lowestValueCapabilityId"] = 162
        capability["highestValueCapabilityId"] = 163

    elif capabilityId == 179:
        capability["name"] = "wifi_signal"
        capability["type"] = "signal"
        capability["category"] = "diag"
        capability["icon"] = "mdi:wifi"

    elif capabilityId == 181:
        # Ignore, same as heat sensor (7, 8)
        return {}

    elif capabilityId == 184:
        capability["name"] = "prog_mode"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:clock-outline"

    elif capabilityId == 196:
        capability["name"] = "prog_01_z1"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 197:
        capability["name"] = "prog_02_z1"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 198:
        capability["name"] = "prog_03_z1"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 199:
        capability["name"] = "prog_04_z1"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 200:
        capability["name"] = "prog_05_z1"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 201:
        capability["name"] = "prog_06_z1"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 202:
        capability["name"] = "prog_07_z1"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 203:
        capability["name"] = "prog_08_z2"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 204:
        capability["name"] = "prog_09_z2"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 205:
        capability["name"] = "prog_10_z2"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 206:
        capability["name"] = "prog_11_z2"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 207:
        capability["name"] = "prog_12_z2"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 208:
        capability["name"] = "prog_13_z2"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 209:
        capability["name"] = "prog_14_z2"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 218:
        capability["name"] = "wifi_connected"
        capability["type"] = "binary"
        capability["category"] = "diag"
        capability["icon"] = "mdi:wifi"

    elif capabilityId == 219:
        capability["name"] = "wifi_ssid"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:wifi"

    elif capabilityId in (222, 226):
        capability["name"] = "away_mode"
        capability["name_0"] = "away_mode_start"
        capability["name_1"] = "away_mode_stop"
        capability["type"] = "away_mode_timestamps"
        capability["category"] = "sensor"
        capability["icon_0"] = "mdi:airplane-takeoff"
        capability["icon_1"] = "mdi:airplane-landing"
        capability["timezoneCapabilityId"] = 315
        if capabilityId == 222:
            capability["capabilityDuplicate"] = 226
        else:
            capability["capabilityDuplicate"] = 222

    elif capabilityId == 230:
        # DHW_CURRENT_HEATING_TYPE in the vendor app's capability enum. On this
        # appliance it takes two values, and toggling the app between "heating
        # allowed permanently" and "heating allowed during the custom ranges"
        # moves it: "0" lifted the restriction and started the resistance within
        # the minute outside the configured ranges, "1" reinstated it and
        # stopped heating. It is written by the app, so it is a setting.
        capability["name"] = "current_heating_type"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:calendar-clock"

    elif capabilityId == 231:
        capability["name"] = "target_temperature"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"
        capability["lowestValueCapabilityId"] = 105301
        capability["highestValueCapabilityId"] = 105304

    elif capabilityId == 232:
        capability["name"] = "boost_total_time"
        capability["type"] = "time"
        capability["category"] = "diagnostic"
        capability["icon"] = "mdi:clock-outline"

    elif capabilityId == 233:
        capability["name"] = "boost_remaining_time"
        capability["type"] = "time"
        capability["category"] = "diagnostic"
        capability["icon"] = "mdi:clock-outline"

    elif 237 <= capabilityId <= 243:
        # Programmed domestic hot water temperature, one capability per day,
        # Monday (237) to Sunday (243), mirroring the daily heating time ranges
        # held by 245-251. The official app presents these on a "hot water
        # quantity" percentage scale of its own, but the value on the wire is
        # the setpoint in degrees: entering prog mode makes the effective
        # setpoint (312) take exactly the value held by the current day.
        capability["name"] = "prog_temperature_%02d" % (capabilityId - 236)
        capability["type"] = "prog_temperature_number"
        capability["category"] = "diag"
        capability["icon"] = "mdi:thermometer-water"
        capability["lowestValueCapabilityId"] = 253
        capability["highestValueCapabilityId"] = 252

    elif capabilityId == 245:
        capability["name"] = "prog_01"
        capability["type"] = "progtime"
        capability["category"] = "diag"

    elif capabilityId == 246:
        capability["name"] = "prog_02"
        capability["type"] = "progtime"
        capability["category"] = "diag"

    elif capabilityId == 247:
        capability["name"] = "prog_03"
        capability["type"] = "progtime"
        capability["category"] = "diag"

    elif capabilityId == 248:
        capability["name"] = "prog_04"
        capability["type"] = "progtime"
        capability["category"] = "diag"

    elif capabilityId == 249:
        capability["name"] = "prog_05"
        capability["type"] = "progtime"
        capability["category"] = "diag"

    elif capabilityId == 250:
        capability["name"] = "prog_06"
        capability["type"] = "progtime"
        capability["category"] = "diag"

    elif capabilityId == 251:
        capability["name"] = "prog_07"
        capability["type"] = "progtime"
        capability["category"] = "diag"

    elif capabilityId == 252:
        capability["name"] = "target_temperature_max"
        capability["type"] = "temperature"
        capability["category"] = "diag"

    elif capabilityId == 253:
        capability["name"] = "target_temperature_min"
        capability["type"] = "temperature"
        capability["category"] = "diag"

    elif capabilityId == 258:
        capability["name"] = "tank_capacity"
        capability["type"] = "volume"
        capability["category"] = "sensor"

    elif capabilityId == 264:
        capability["name"] = "condenser_temperature"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 265:
        capability["name"] = "tank_middle_temperature"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 266:
        capability["name"] = "tank_top_temperature"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 267:
        capability["name"] = "tank_bottom_temperature"
        capability["type"] = "temperature"
        capability["category"] = "sensor"

    elif capabilityId == 268:
        capability["name"] = "v40_water_available"
        capability["type"] = "volume"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-thermometer"

    elif capabilityId == 269:
        # Some models, the ACI HYB water heaters among them, carry this
        # capability but never populate it: it stays null while the appliance
        # does report water usage, through the consumptions endpoint. Skip it
        # rather than leave an entity that can only ever read unknown.
        if capabilityValue is None:
            return {}

        capability["name"] = "water_consumption"
        capability["type"] = "water_consumption"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-pump"

    elif capabilityId == 270:
        capability["name"] = "v40_water_capacity"
        capability["type"] = "volume"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-thermometer"

    elif capabilityId == 271:
        capability["name"] = "hot_water_available"
        capability["type"] = "percentage"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-percent"

    elif capabilityId == 280:
        capability["name"] = "cold_water_temperature"
        capability["type"] = "temperature"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:coolant-temperature"

    elif capabilityId == 292:
        capability["name"] = "hot_water_level_requested"
        capability["type"] = "int"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-plus"

    elif capabilityId == 293:
        capability["name"] = "current_hot_water_level"
        capability["type"] = "int"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:water-check"

    elif capabilityId == 283:
        capability["name"] = "off_peak_hours"
        capability["type"] = "binary"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:clock-outline"

    elif capabilityId == 315:
        capability["name"] = "timezone"
        capability["type"] = "timezone"
        capability["category"] = "diag"
        capability["icon"] = "mdi:map-clock-outline"

    elif capabilityId == 316:
        capability["name"] = "interface_fw"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:tag"

    elif capabilityId == 335:
        capability["name"] = "serial_number"
        capability["type"] = "string"
        capability["category"] = "diag"
        capability["icon"] = "mdi:tag"

    elif capabilityId == 100402:
        capability["name"] = "number_of_hours_burner"
        capability["type"] = "int"
        capability["category"] = "diag"
        capability["icon"] = "mdi:fire"

    elif capabilityId == 100406:
        capability["name"] = "number_of_starts_burner"
        capability["type"] = "int"
        capability["category"] = "diag"
        capability["icon"] = "mdi:fire"

    elif capabilityId == 100505:
        capability["name"] = "powerful_mode"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:wind-power"

    elif capabilityId == 100506:
        if modelInfos["type"] == CozytouchDeviceType.TOWEL_RACK:
            capability = {}
        else:
            capability["name"] = "presence_mode"
            capability["type"] = "switch"
            capability["category"] = "sensor"
            capability["icon"] = "mdi:account"

    elif capabilityId == 100507:
        capability["name"] = "eco_mode"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:flower-outline"

    elif capabilityId == 100320:
        capability["name"] = "prog_heat_monday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100321:
        capability["name"] = "prog_heat_tuesday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100322:
        capability["name"] = "prog_heat_wednesday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100323:
        capability["name"] = "prog_heat_thursday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100324:
        capability["name"] = "prog_heat_friday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100325:
        capability["name"] = "prog_heat_saturday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100326:
        capability["name"] = "prog_heat_sunday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100327:
        capability["name"] = "prog_cool_monday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100328:
        capability["name"] = "prog_cool_tuesday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100329:
        capability["name"] = "prog_cool_wednesday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100330:
        capability["name"] = "prog_cool_thursday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100331:
        capability["name"] = "prog_cool_friday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100332:
        capability["name"] = "prog_cool_saturday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100333:
        capability["name"] = "prog_cool_sunday"
        capability["type"] = "prog"
        capability["category"] = "diag"

    elif capabilityId == 100802:
        capability["name"] = "quiet_mode"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:fan-minus"

    elif capabilityId == 100804:
        capability["name"] = "swing_mode"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:arrow-oscillating"

    elif capabilityId == 104044:
        capability["name"] = "boost_mode"
        capability["type"] = "switch"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:heat-wave"

    elif capabilityId == 104047:
        # Boost timeout max. in minutes
        capability["name"] = "boost_timeout_max"
        capability["type"] = "minutes_adjustment_number"
        capability["category"] = "diag"
        capability["icon"] = "mdi:clock-outline"
        capability["lowest_value"] = 5
        capability["highest_value"] = 60
        capability["step"] = 5

    elif capabilityId == 105122:
        # Unix timestamp at which the running boost ends. ACI HYB water heaters
        # do not expose capability 233 (boost remaining time), they report the
        # end time here instead, and reset it to 0 once the boost is over.
        capability["name"] = "boost_end_time"
        capability["type"] = "timestamp"
        capability["category"] = "sensor"
        capability["icon"] = "mdi:clock-end"

    elif capabilityId == 105300:
        capability["name"] = "water_temperature_limit"
        capability["type"] = "temperature"
        capability["category"] = "diag"

    elif capabilityId == 105304:
        capability["name"] = "max_target_temperature_derogation"
        capability["type"] = "temperature"
        capability["category"] = "diag"

    elif capabilityId == 105906:
        # The setpoint currently applied, expressed as a percentage of the
        # 15-65 degree span: it moved to 100, 94 and 86 in lockstep with 312
        # reading 65, 62 and 58, which is exactly (T - 15) / 50 * 100.
        capability["name"] = "v40_applied_setpoint"
        capability["type"] = "temperature_percent_adjustment_number"
        capability["category"] = "diag"
        capability["temperatureMin"] = 15.0
        capability["temperatureMax"] = 65.0

    elif capabilityId == 105907:
        # Same percentage scale, tracking capability 22 instead.
        capability["name"] = "v40_setpoint_set_by_user"
        capability["type"] = "temperature_percent_adjustment_number"
        capability["category"] = "diag"
        capability["temperatureMin"] = 15.0
        capability["temperatureMax"] = 65.0

    elif capabilityId == 312:
        # The setpoint the appliance is applying right now, which follows the
        # active mode rather than a stored preference: it went to 65 under
        # boost, back to 50 in eco+, and to the value held by the current day of
        # the program in prog mode, across five observed mode changes.
        capability["name"] = "applied_target_temperature"
        capability["type"] = "temperature_adjustment_number"
        capability["category"] = "sensor"

    elif capabilityId == 228:
        capability["name"] = "absence_dhw_temperature"
        capability["type"] = "temperature"
        capability["category"] = "diag"

    # Descriptors and limits published by the appliance, named after the
    # capability list contributed in upstream issue #86. Several of them are
    # corroborated by this device: 330 reads 15 and every programmed time it
    # reports is a multiple of 15, 244 reads 3 and the daily time ranges hold
    # exactly three slots, 236 reads 1 and only the first setpoint slot is
    # ever used, and 307 reads 480 minutes where the app states off-peak must
    # cover at least 8 hours a day. They are diagnostics: none of them moved
    # over three days of normal use.

    elif capabilityId == 150:
        capability["name"] = "error_code_home"
        capability["type"] = "string"
        capability["value_type"] = CozytouchCapabilityVariableType.ARRAY
        capability["category"] = "diag"

    elif capabilityId == 164:
        capability["name"] = "possible_lift_consumption_types"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 168:
        capability["name"] = "available_modes"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 188:
        capability["name"] = "home_services_capabilities"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 223:
        capability["name"] = "available_heating_type"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 224:
        capability["name"] = "estimation_support"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 236:
        capability["name"] = "dhw_max_milestones_per_day"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 244:
        capability["name"] = "dhw_max_prog_ranges_per_day"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 290:
        capability["name"] = "error_code"
        capability["type"] = "string"
        capability["value_type"] = CozytouchCapabilityVariableType.ARRAY
        capability["category"] = "diag"

    elif capabilityId == 307:
        capability["name"] = "min_heating_duration_period_for_one_day"
        capability["type"] = "time"
        capability["category"] = "diag"

    elif capabilityId == 329:
        capability["name"] = "min_number_programming_range_per_day"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 330:
        capability["name"] = "dhw_prog_range_step"
        capability["type"] = "time"
        capability["category"] = "diag"

    elif capabilityId == 331:
        capability["name"] = "max_duration_prog_range"
        capability["type"] = "time"
        capability["category"] = "diag"

    elif capabilityId == 332:
        capability["name"] = "min_duration_prog_range"
        capability["type"] = "time"
        capability["category"] = "diag"

    elif capabilityId == 333:
        capability["name"] = "max_heating_duration_period_for_one_day"
        capability["type"] = "time"
        capability["category"] = "diag"

    elif capabilityId == 336:
        capability["name"] = "dhw_hmi_capabilities"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 337:
        capability["name"] = "dhw_main_cursor_info"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 338:
        capability["name"] = "dhw_secondary_cursor_info"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 339:
        capability["name"] = "dhw_hmi_data_inside"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 340:
        capability["name"] = "dhw_water_setpoint_step"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 351:
        capability["name"] = "home_connectivity_display"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 381:
        capability["name"] = "device_ble_pairing_compatibility"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 105011:
        capability["name"] = "supported_modes"
        capability["type"] = "int"
        capability["category"] = "diag"

    elif capabilityId == 105012:
        capability["name"] = "supported_heating_type"
        capability["type"] = "int"
        capability["category"] = "diag"

    else:
        return None

    return capability
