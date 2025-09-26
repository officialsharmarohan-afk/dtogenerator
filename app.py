import json
import os

# Simple DTO generator from JSON payloads
def generate_dto(class_name, json_obj):
    lines = [f"class {class_name}:"]
    if not json_obj:
        lines.append("    pass")
        return "\n".join(lines)

    for key, value in json_obj.items():
        py_type = type(value).__name__
        lines.append(f"    {key}: {py_type}")
    return "\n".join(lines)

if __name__ == "__main__":
    sample_json = {
        "id": 1,
        "name": "Sample",
        "isActive": True,
        "balance": 123.45
    }
    dto_code = generate_dto("SampleDTO", sample_json)
    with open("SampleDTO.py", "w") as f:
        f.write(dto_code)
    print("DTO generated in SampleDTO.py")
