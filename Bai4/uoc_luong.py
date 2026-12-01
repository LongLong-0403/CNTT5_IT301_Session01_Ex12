SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def normalize(complexity):
    text = "".join(complexity.split())
    text = text.replace("N", "n").replace("²", "^2")
    if text.startswith("o"):
        text = "O" + text[1:]

    for standard in SUPPORTED:
        if text == standard.replace(" ", ""):
            return standard
    return None


def halvings(n):
    count = 0
    while n > 1:  # Mỗi lượt giảm một nửa: O(log n).
        n //= 2
        count += 1
    return count


def estimate_steps(complexity, n):
    complexity = normalize(complexity)
    if complexity is None or n <= 0:
        return None

    if complexity == "O(1)":
        steps = 1
    elif complexity == "O(log n)":
        steps = halvings(n)
    elif complexity == "O(n)":
        steps = n
    elif complexity == "O(n log n)":
        steps = n * halvings(n)
    else:
        steps = n * n  # Tính trực tiếp, không lặp n² lần.

    return max(1, steps)


def growth_ratio(complexity, n1, n2):
    steps1 = estimate_steps(complexity, n1)
    steps2 = estimate_steps(complexity, n2)
    if steps1 is None or steps2 is None:
        return None
    return round(steps2 / steps1, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    if normalize(complexity) is None:
        return f"Không hỗ trợ độ phức tạp {complexity.strip()}."
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    steps = estimate_steps(complexity, n)
    allowed = steps_per_second * seconds

    if steps <= allowed:
        return (
            f"Kịp: cần khoảng {steps} bước, "
            f"khung giờ cho phép {allowed} bước."
        )
    return (
        f"Không kịp: cần khoảng {steps} bước, "
        f"vượt {steps - allowed} bước."
    )