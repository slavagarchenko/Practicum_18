import json
import xml.etree.ElementTree as ET
from functools import wraps
from typing import Callable, Any, Optional
import yaml


def to_format(format_type: Optional[str] = None) -> Callable:
    """
    Decorator that converts the return value of a function to specified format.

    Supported formats: JSON, XML, YAML.
    Default format (format_type=None) is JSON.

    Args:
        format_type: Output format ('json', 'xml', 'yaml') or None for JSON.

    Returns:
        Decorated function that returns formatted string representation.
    """
    def decorator(func: Callable[..., Any]) -> Callable[..., str]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:
            result = func(*args, **kwargs)

            if format_type is None or format_type.lower() == 'json':
                return json.dumps(result, ensure_ascii=False, indent=2)

            elif format_type.lower() == 'xml':
                return _convert_to_xml(result)

            elif format_type.lower() == 'yaml':
                return yaml.dump(result, allow_unicode=True, default_flow_style=False)

            else:
                raise ValueError(f"Unsupported format: {format_type}. "
                                 f"Supported formats: json, xml, yaml")

        return wrapper

    return decorator


def _convert_to_xml(data: Any, root_name: str = "root") -> str:
    """
    Convert Python data structure to XML string.

    Args:
        data: Data to convert (dict, list, or primitive type).
        root_name: Name for the root element.

    Returns:
        XML string representation.
    """
    def build_element(parent: ET.Element, key: str, value: Any) -> None:
        if isinstance(value, dict):
            element = ET.SubElement(parent, key)
            for k, v in value.items():
                build_element(element, k, v)
        elif isinstance(value, list):
            element = ET.SubElement(parent, key)
            for item in value:
                build_element(element, "item", item)
        else:
            element = ET.SubElement(parent, key)
            element.text = str(value)

    root = ET.Element(root_name)
    if isinstance(data, dict):
        for key, value in data.items():
            build_element(root, key, value)
    else:
        build_element(root, "value", data)

    return ET.tostring(root, encoding='unicode')


@to_format()
def get_user_json(name: str, age: int, email: str) -> dict:
    """Return user data in JSON format (default)."""
    return {"name": name, "age": age, "email": email}


@to_format('json')
def get_products_json() -> list:
    """Return products list in JSON format."""
    return [
        {"id": 1, "name": "Laptop", "price": 999.99},
        {"id": 2, "name": "Mouse", "price": 29.99}
    ]


@to_format('xml')
def get_user_xml(name: str, age: int, email: str) -> dict:
    """Return user data in XML format."""
    return {
        "user": {
            "name": name,
            "age": age,
            "email": email,
            "address": {
                "city": "Moscow",
                "country": "Russia"
            }
        }
    }


@to_format('xml')
def get_products_xml() -> list:
    """Return products list in XML format."""
    return [
        {"product": {"id": 1, "name": "Laptop", "price": 999.99}},
        {"product": {"id": 2, "name": "Mouse", "price": 29.99}}
    ]


@to_format('yaml')
def get_user_yaml(name: str, age: int, email: str) -> dict:
    """Return user data in YAML format."""
    return {
        "user": {
            "name": name,
            "age": age,
            "email": email,
            "preferences": ["coding", "reading", "music"],
            "active": True
        }
    }


@to_format('yaml')
def get_config_yaml() -> dict:
    """Return configuration data in YAML format."""
    return {
        "database": {
            "host": "localhost",
            "port": 5432,
            "name": "myapp"
        },
        "logging": {
            "level": "INFO",
            "file": "app.log"
        }
    }


def main() -> None:
    """Demonstrate the to_format decorator with user input."""
    print("Choose a function to test:")
    print("1. Get user info (JSON format)")
    print("2. Get products list (JSON format)")
    print("3. Get user info (XML format)")
    print("4. Get products list (XML format)")
    print("5. Get user info (YAML format)")
    print("6. Get configuration (YAML format)")

    choice = input("Enter your choice (1-6): ").strip()

    match choice:
        case "1":
            name = input("Enter name: ")
            try:
                age = int(input("Enter age: "))
                email = input("Enter email: ")
                print("\n" + "=" * 60)
                print("JSON FORMAT (default)")
                print("=" * 60)
                print(get_user_json(name, age, email))
            except ValueError:
                print("Invalid input. Age must be an integer.")

        case "2":
            print("\n" + "=" * 60)
            print("JSON FORMAT")
            print("=" * 60)
            print(get_products_json())

        case "3":
            name = input("Enter name: ")
            try:
                age = int(input("Enter age: "))
                email = input("Enter email: ")
                print("\n" + "=" * 60)
                print("XML FORMAT")
                print("=" * 60)
                print(get_user_xml(name, age, email))
            except ValueError:
                print("Invalid input. Age must be an integer.")

        case "4":
            print("\n" + "=" * 60)
            print("XML FORMAT")
            print("=" * 60)
            print(get_products_xml())

        case "5":
            name = input("Enter name: ")
            try:
                age = int(input("Enter age: "))
                email = input("Enter email: ")
                print("\n" + "=" * 60)
                print("YAML FORMAT")
                print("=" * 60)
                print(get_user_yaml(name, age, email))
            except ValueError:
                print("Invalid input. Age must be an integer.")

        case "6":
            print("\n" + "=" * 60)
            print("YAML FORMAT")
            print("=" * 60)
            print(get_config_yaml())

        case _:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
