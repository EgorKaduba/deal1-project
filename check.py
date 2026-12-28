import subprocess, sys, os, importlib.util

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout

errors = []

# 1. Коммит со скидкой есть в main
log = run("git log --oneline main")
if "discount" not in log.lower() and "new year" not in log.lower():
    errors.append("В main нет коммита со скидкой (merge не выполнен или коммит не найден)")

# 2. Файл discount.py есть
if not os.path.exists("discount.py"):
    errors.append("Нет файла discount.py в папке проекта")

# 3. Функция работает
if os.path.exists("discount.py"):
    try:
        spec = importlib.util.spec_from_file_location("discount", "discount.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if abs(mod.apply_discount(1000) - 850.0) > 0.01:
            errors.append("apply_discount(1000) вернула не 850.0")
    except Exception as e:
        errors.append(f"Ошибка при импорте discount.py: {e}")

# 4. Нет конфликтных маркеров
if os.path.exists("discount.py"):
    with open("discount.py", encoding="utf-8") as f:
        if "<<<<<<<" in f.read():
            errors.append("В discount.py остались конфликтные маркеры")

if errors:
    print("❌ Дело 1 не сдано:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
else:
    print("✅ Дело 1 сдано! Молодцы.")
    sys.exit(0)