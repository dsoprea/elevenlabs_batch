"""Convert values to JSON-serializable native types."""

import datetime
import decimal


def convert_value_to_json_native_types(value):
    """
    Recursively convert ``value`` to JSON-native Python types.
    """

    if isinstance(value, decimal.Decimal):
        if value == value.to_integral_value():
            return int(value)

        return float(value)

    if isinstance(value, (datetime.datetime, datetime.date)):
        return value.isoformat()

    if isinstance(value, dict):
        converted = {}

        for key in value.keys():
            converted[key] = convert_value_to_json_native_types(value[key])

        return converted

    if isinstance(value, list):
        converted_list = []

        for element in value:
            converted_list.append(convert_value_to_json_native_types(element))

        return converted_list

    if isinstance(value, tuple):
        converted_tuple = []

        for element in value:
            converted_tuple.append(convert_value_to_json_native_types(element))

        return tuple(converted_tuple)

    if isinstance(value, set):
        sorted_elements = sorted(value, key=lambda element: repr(element))
        converted_set = []

        for element in sorted_elements:
            converted_set.append(convert_value_to_json_native_types(element))

        return converted_set

    return value