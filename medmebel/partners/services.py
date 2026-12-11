import math


def calculate_discount(total_quantity: int) -> int:
    if total_quantity < 0:
        raise ValueError('Количество не может быть отрицательным')
    if total_quantity < 10_000:
        return 0
    elif total_quantity < 50_000:
        return 5
    elif total_quantity < 300_000:
        return 10
    else:
        return 15


def calculate_material(product_type_id: int,
                       material_type_id: int,
                       quantity: int,
                       param1: float,
                       param2: float) -> int:
    from .models import ProductType, MaterialType
    if not isinstance(quantity, int) or quantity <= 0:
        return -1
    if not isinstance(param1, (int, float)) or param1 <= 0:
        return -1
    if not isinstance(param2, (int, float)) or param2 <= 0:
        return -1
    try:
        product_type = ProductType.objects.get(pk=product_type_id)
        material_type = MaterialType.objects.get(pk=material_type_id)
        coefficient = float(product_type.coefficient)
        defect_percent = float(material_type.defect_percent)
        base_per_unit = param1 * param2 * coefficient
        with_defect = base_per_unit * (1 + defect_percent / 100.0)
        return math.ceil(with_defect * quantity)
    except Exception:
        return -1