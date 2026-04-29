def detect_type(v):
    if v is None:
        return "null"
    elif isinstance(v, bool):
        return "bool"
    elif isinstance(v, int):
        return "int"
    elif isinstance(v, float):
        return "float"
    elif isinstance(v, str):
        return "str"
    elif isinstance(v, list):
        return "list"
    elif isinstance(v, dict):
        return "dict"
    else:
        return "unknown"
