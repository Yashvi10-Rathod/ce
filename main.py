#1. Student Result Management API



import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "student_result.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Student(BaseModel):
    id: int
    name: str
    marks: float = Field(ge=0)
    total_marks: float = Field(gt=0)

    @property
    def check_marks(self):
        return self.marks <= self.total_marks

@app.post("/students")
def add_student(s: Student):
    if s.marks > s.total_marks:
        raise HTTPException(422, "Marks cannot exceed total marks")
    data = load()
    if any(x["id"] == s.id for x in data):
        raise HTTPException(409, "Student already exists")
    data.append(s.model_dump())
    save(data)
    return {"message": "Student added"}

@app.get("/students")
def get_students():
    data = load()
    result = [s for s in data if s["marks"] / s["total_marks"] * 100 > 70]
    if not result:
        raise HTTPException(404, "No students found")
    return result

@app.put("/students/{id}")
def update_student(id: int, s: Student):
    if s.marks > s.total_marks:
        raise HTTPException(422, "Invalid marks")
    data = load()
    for i, x in enumerate(data):
        if x["id"] == id:
            updated = s.model_dump()
            updated["id"] = id
            data[i] = updated
            save(data)
            return {"message": "Student updated"}
    raise HTTPException(404, "Student not found")





#2 Employee Salary Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "employee_salary.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Employee(BaseModel):
    id: int
    name: str
    department: str
    basic_salary: float = Field(gt=0)

@app.post("/employees")
def add_employee(e: Employee):
    if not e.department.strip():
        raise HTTPException(400, "Department cannot be empty")
    data = load()
    if any(x["id"] == e.id for x in data):
        raise HTTPException(409, "Employee already exists")
    data.append(e.model_dump())
    save(data)
    return {"message": "Employee added"}

@app.get("/employees")
def annual_salary():
    data = load()
    return [
        {**e, "annual_salary": e["basic_salary"] * 12}
        for e in data
    ]

@app.delete("/employees/{id}")
def delete_employee(id: int):
    data = load()
    for e in data:
        if e["id"] == id:
            data.remove(e)
            save(data)
            return {"message": "Employee deleted"}
    raise HTTPException(404, "Employee not found")



#3Product Discount Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "product_discount.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Product(BaseModel):
    id: int
    product_name: str
    price: float = Field(ge=0)
    category: str

@app.post("/products")
def add_product(p: Product):
    if not p.product_name.strip():
        raise HTTPException(400, "Product name required")
    data = load()
    if any(x["id"] == p.id for x in data):
        raise HTTPException(409, "Product already exists")
    data.append(p.model_dump())
    save(data)
    return {"message": "Product added"}

@app.get("/products/discount")
def get_discount():
    data = load()
    return [
        {**p, "selling_price": round(p["price"] * 0.90, 2)}
        for p in data
    ]

@app.get("/products/category/{category}")
def get_category(category: str):
    data = load()
    result = [
        p for p in data
        if p["category"].lower() == category.lower()
    ]
    if not result:
        raise HTTPException(404, "Category not found")
    return result


#4 .Library Book Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "library_books.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Book(BaseModel):
    id: int
    title: str
    author: str
    available_copies: int = Field(ge=0)

class Copies(BaseModel):
    available_copies: int = Field(ge=0)

@app.post("/books")
def add_book(b: Book):
    data = load()
    if any(x["id"] == b.id for x in data):
        raise HTTPException(409, "Book already exists")
    data.append(b.model_dump())
    save(data)
    return {"message": "Book added"}

@app.patch("/books/{id}")
def update_book(id: int, b: Copies):
    data = load()
    for book in data:
        if book["id"] == id:
            if book["available_copies"] == 0:
                raise HTTPException(409, "Book currently unavailable")
            book["available_copies"] = b.available_copies
            save(data)
            return {"message": "Copies updated"}
    raise HTTPException(404, "Book not found")

@app.get("/books")
def get_books():
    data = load()
    return [b for b in data if b["available_copies"] > 0]



#5.Movie Rating API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "movie_ratings.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Movie(BaseModel):
    id: int
    movie_name: str
    genre: str
    rating: float = Field(ge=0, le=10)

@app.post("/movies")
def add_movie(m: Movie):
    if not m.genre.strip():
        raise HTTPException(400, "Genre cannot be empty")
    data = load()
    if any(x["id"] == m.id for x in data):
        raise HTTPException(409, "Movie already exists")
    data.append(m.model_dump())
    save(data)
    return {"message": "Movie added"}

@app.get("/movies/high-rated")
def high_rated():
    result = [m for m in load() if m["rating"] > 8]
    if not result:
        raise HTTPException(404, "No movies found")
    return result

@app.get("/movies/sorted")
def sorted_movies():
    return sorted(load(), key=lambda x: x["rating"], reverse=True)


#6Customer Purchase Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "customer_purchases.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Purchase(BaseModel):
    id: int
    customer_name: str
    product_name: str
    quantity: int = Field(gt=0)

@app.post("/purchases")
def add_purchase(p: Purchase):
    if not p.customer_name.strip() or p.customer_name.strip().isdigit():
        raise HTTPException(400, "Invalid customer name")
    data = load()
    if any(x["id"] == p.id for x in data):
        raise HTTPException(409, "Purchase already exists")
    data.append(p.model_dump())
    save(data)
    return {"message": "Purchase added"}

@app.get("/purchases/total")
def customer_total():
    data = load()
    result = {}
    for p in data:
        name = p["customer_name"]
        result[name] = result.get(name, 0) + p["quantity"]
    return result

@app.delete("/purchases/{id}")
def delete_purchase(id: int):
    data = load()
    for p in data:
        if p["id"] == id:
            data.remove(p)
            save(data)
            return {"message": "Purchase deleted"}
    raise HTTPException(404, "Purchase not found")

@app.get("/purchases/customer/{name}")
def customer_purchases(name: str):
    result = [p for p in load() if p["customer_name"].lower() == name.lower()]
    if not result:
        raise HTTPException(404, "No purchases found")
    return result


#7Bank Account Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "bank_accounts.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class BankAccount(BaseModel):
    account_id: int
    customer_name: str
    balance: float = Field(ge=0)

class Deposit(BaseModel):
    amount: float = Field(gt=0)

@app.post("/accounts")
def create_account(a: BankAccount):
    data = load()
    if any(x["account_id"] == a.account_id for x in data):
        raise HTTPException(409, "Account already exists")
    data.append(a.model_dump())
    save(data)
    return {"message": "Account created"}

@app.patch("/accounts/{id}/deposit")
def deposit(id: int, d: Deposit):
    data = load()
    for a in data:
        if a["account_id"] == id:
            a["balance"] += d.amount
            save(data)
            return a
    raise HTTPException(404, "Account not found")

@app.get("/accounts/{id}")
def get_account(id: int):
    data = load()
    for a in data:
        if a["account_id"] == id:
            return a
    raise HTTPException(404, "Account not found")

#8.Attendance Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "student_attendance.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Attendance(BaseModel):
    id: int
    student_name: str
    total_classes: int = Field(gt=0)
    present_classes: int = Field(ge=0)

@app.post("/attendance")
def add_attendance(a: Attendance):
    if a.present_classes > a.total_classes:
        raise HTTPException(422, "Present classes exceed total")
    data = load()
    if any(x["id"] == a.id for x in data):
        raise HTTPException(409, "Student already exists")
    data.append(a.model_dump())
    save(data)
    return {"message": "Attendance added"}

@app.get("/attendance")
def attendance_percentage():
    data = load()
    return [
        {**a, "percentage": round(a["present_classes"] / a["total_classes"] * 100, 2)}
        for a in data
    ]

@app.get("/attendance/low")
def low_attendance():
    result = [
        {**a, "percentage": round(a["present_classes"] / a["total_classes"] * 100, 2)}
        for a in load()
        if a["present_classes"] / a["total_classes"] * 100 < 75
    ]
    if not result:
        raise HTTPException(404, "No students below 75%")
    return result


#9
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "restaurant_orders.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Order(BaseModel):
    order_id: int
    customer_name: str
    food_item: str
    quantity: int = Field(gt=0, le=50)
    price_per_item: float

class UpdateQuantity(BaseModel):
    quantity: int = Field(gt=0, le=50)

@app.post("/orders")
def add_order(o: Order):
    if o.price_per_item <= 0:
        raise HTTPException(400, "Price must be positive")
    data = load()
    if any(x["order_id"] == o.order_id for x in data):
        raise HTTPException(409, "Order already exists")
    data.append(o.model_dump())
    save(data)
    return {"message": "Order placed"}

@app.get("/orders/bills")
def get_bills():
    data = load()
    return [
        {**o, "total_bill": o["quantity"] * o["price_per_item"]}
        for o in data
    ]

@app.patch("/orders/{id}")
def update_order(id: int, q: UpdateQuantity):
    data = load()
    for o in data:
        if o["order_id"] == id:
            o["quantity"] = q.quantity
            save(data)
            return {"message": "Quantity updated"}
    raise HTTPException(404, "Order not found")



#10Vehicle Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "vehicle_management.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Vehicle(BaseModel):
    id: int
    vehicle_name: str
    vehicle_type: str
    price: float = Field(ge=0)

@app.post("/vehicles")
def add_vehicle(v: Vehicle):
    data = load()
    if any(x["id"] == v.id for x in data):
        raise HTTPException(409, "Vehicle already exists")
    data.append(v.model_dump())
    save(data)
    return {"message": "Vehicle registered"}

@app.get("/vehicles/range")
def get_vehicles(min_price: float, max_price: float):
    if min_price > max_price:
        raise HTTPException(400, "Minimum price cannot exceed maximum")
    result = [
        v for v in load()
        if min_price <= v["price"] <= max_price
    ]
    if not result:
        raise HTTPException(404, "No vehicles found")
    return result

@app.put("/vehicles/{id}")
def update_vehicle(id: int, v: Vehicle):
    data = load()
    for i, vehicle in enumerate(data):
        if vehicle["id"] == id:
            updated = v.model_dump()
            updated["id"] = id
            data[i] = updated
            save(data)
            return {"message": "Vehicle updated"}
    raise HTTPException(404, "Vehicle not found")

#11. Inventory Stock Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "inventory_stock.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Inventory(BaseModel):
    id: int
    item_name: str
    stock_quantity: int = Field(ge=0, le=10000)
    minimum_stock: int = Field(ge=0)

class StockUpdate(BaseModel):
    stock_quantity: int = Field(ge=0, le=10000)

@app.post("/inventory")
def add_item(i: Inventory):
    if i.minimum_stock > 10000:
        raise HTTPException(400, "Minimum stock exceeds limit")
    data = load()
    if any(x["id"] == i.id for x in data):
        raise HTTPException(409, "Item already exists")
    data.append(i.model_dump())
    save(data)
    return {"message": "Item added"}

@app.get("/inventory/low-stock")
def low_stock():
    data = load()
    return [
        i for i in data
        if i["stock_quantity"] < i["minimum_stock"]
    ]

@app.patch("/inventory/{id}")
def update_stock(id: int, s: StockUpdate):
    data = load()
    for i in data:
        if i["id"] == id:
            i["stock_quantity"] = s.stock_quantity
            save(data)
            return {"message": "Stock updated"}
    raise HTTPException(404, "Item not found")


#12  Course Registration API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "course_registrations.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Registration(BaseModel):
    course_id: int
    course_name: str
    student_name: str
    credits: int = Field(ge=1, le=6)

@app.post("/registrations")
def add_registration(r: Registration):
    data = load()
    if any(
        x["course_id"] == r.course_id and
        x["student_name"].lower() == r.student_name.lower()
        for x in data
    ):
        raise HTTPException(409, "Already registered")
    data.append(r.model_dump())
    save(data)
    return {"message": "Registration successful"}

@app.get("/registrations/{course_id}")
def get_registrations(course_id: int):
    data = load()
    result = [r for r in data if r["course_id"] == course_id]
    if not result:
        raise HTTPException(404, "Course or registrations not found")
    return result

@app.delete("/registrations/{course_id}/{student_name}")
def delete_registration(course_id: int, student_name: str):
    data = load()
    for r in data:
        if (
            r["course_id"] == course_id and
            r["student_name"].lower() == student_name.lower()
        ):
            data.remove(r)
            save(data)
            return {"message": "Registration cancelled"}
    raise HTTPException(404, "Registration not found")

#13 Expense Tracker API


import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI()
FILE = "expense_tracker.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

class Expense(BaseModel):
    id: int
    category: str
    description: str
    amount: float = Field(gt=0)

@app.post("/expenses")
def add_expense(e: Expense):
    data = load()
    if any(x["id"] == e.id for x in data):
        raise HTTPException(409, "Expense already exists")
    data.append(e.model_dump())
    save(data)
    return {"message": "Expense added"}

@app.get("/expenses/total")
def category_total():
    data = load()
    result = {}
    for e in data:
        category = e["category"]
        result[category] = result.get(category, 0) + e["amount"]
    return result

@app.get("/expenses/filter")
def filter_expenses(amount: float = Query(...)):
    result = [e for e in load() if e["amount"] > amount]
    return result

@app.get("/expenses/category/{category}")
def get_category(category: str):
    result = [
        e for e in load()
        if e["category"].lower() == category.lower()
    ]
    if not result:
        raise HTTPException(404, "Category not found")
    return result

#14 14. IRIS API


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pickle
import numpy as np

app = FastAPI(title="Iris Flower Prediction API")

# Load trained model
with open("iris_model.pkl", "rb") as file:
    model = pickle.load(file)


# Input data
class IrisData(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


# Home endpoint
@app.get("/")
def home():
    return {"message": "Iris Prediction API is running"}


# Prediction endpoint
@app.post("/predict")
def predict_iris(data: IrisData):

    try:
        # Prepare input
        input_data = np.array([[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]])

        # Predict flower class
        prediction = model.predict(input_data)

        # Convert class number to flower name
        flower_names = {
            0: "Setosa",
            1: "Versicolor",
            2: "Virginica"
        }

        result = flower_names.get(int(prediction[0]))

        if result is None:
            raise HTTPException(
                status_code=500,
                detail="Unknown flower prediction"
            )

        return {
            "prediction": result,
            "message": "Flower predicted successfully"
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error while predicting flower"
        )

##pip install fastapi uvicorn numpy scikit-learn
##uvicorn main:app --reload





#14 Package API

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pickle
import numpy as np

app = FastAPI(title="Student Package Prediction API")

# Load trained model
with open("package_model.pkl", "rb") as file:
    model = pickle.load(file)


# Input data
class StudentData(BaseModel):
    cgpa: float = Field(ge=0, le=10)
    marks: float = Field(ge=0, le=100)


# Home endpoint
@app.get("/")
def home():
    return {"message": "Package Prediction API is running"}


# Prediction endpoint
@app.post("/predict")
def predict_package(data: StudentData):

    try:
        # Prepare input
        input_data = np.array([[
            data.cgpa,
            data.marks
        ]])

        # Predict package
        prediction = model.predict(input_data)

        package = float(prediction[0])

        if package < 0:
            raise HTTPException(
                status_code=500,
                detail="Invalid package prediction"
            )

        return {
            "cgpa": data.cgpa,
            "marks": data.marks,
            "predicted_package": round(package, 2),
            "unit": "LPA",
            "message": "Package predicted successfully"
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error while predicting package"
        )






