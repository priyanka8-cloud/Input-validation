import json
import traceback

def validate_inputs(func):
    def wrapper(*args, **kwargs):
        try:
            for a in args:
                if a is None:
                    raise ValueError("Argument cannot be null")

                if isinstance(a, str) and a.strip() == "":
                    raise ValueError("String argument cannot be empty")

                if isinstance(a, (int, float)) and a < 0:
                    raise ValueError("Numeric argument must be >= 0")

            return func(*args, **kwargs)

        except Exception as e:
            with open("invalid_calls.txt", "a") as f:
                f.write(f"\nInvalid call to {func.__name__}: {args}\n")
                f.write(traceback.format_exc())
            print("Invalid input! Logged to invalid_calls.txt")
    return wrapper

def read_json():
    with open("products.json", "r") as f:
        return json.load(f)


def write_json(data):
    with open("products.json", "w") as f:
        json.dump(data, f, indent=4)

@validate_inputs
def add_product(id, name, price):
    data = read_json()
    data["id"] = id
    data["name"] = name
    data["price"] = price
    write_json(data)
    print("Product added:", data)


@validate_inputs
def update_price(id, new_price):
    data = read_json()
    if data["id"] == id:
        data["price"] = new_price
        write_json(data)
        print("Price updated:", data)
    else:
        print("Product ID not found!")

add_product(101,"Laptop",45000)
update_price(101,9000)


