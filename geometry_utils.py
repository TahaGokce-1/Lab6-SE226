def circle_area(r):
    if r <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 3.14 * r * r


def circle_perimeter(r):
    if r <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 2 * 3.14 * r


def rectangle_area(w, h):
    if w <= 0 or h <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return w * h


def rectangle_perimeter(w, h):
    if w <= 0 or h <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 2 * (w + h)


def triangle_area(b, h):
    if b <= 0 or h <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 0.5 * b * h