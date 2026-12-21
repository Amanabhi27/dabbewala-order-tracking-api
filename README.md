# Dabbewala – Food Delivery Order Tracking API

A RESTful API built using **FastAPI and Python** to track food delivery orders across different stages, from kitchen preparation to final delivery. The application allows delivery staff to update order statuses, filter orders using multiple parameters, and view daily order summaries.

## Problem Statement

A Mumbai-based tiffin delivery service needs an order tracking system to monitor orders as they move through different delivery stages. Delivery staff update the order status at each checkpoint, helping the service track the progress of every order.

## Key Features

- **Order Tracking:** Track orders throughout the delivery lifecycle.
- **Status Transitions:** Manage order statuses such as preparing, picked_up, in_transit, and delivered.
- **Order Filtering:** Filter orders using multiple parameters.
- **Daily Summary:** Retrieve daily order statistics through a dashboard endpoint.
- **Database Integration:** Store and manage order information.
- **Modular Architecture:** Separate order management and statistics routes.

## Technology Stack

- Python
- FastAPI
- SQLModel / SQLAlchemy (as used in the project)
- SQLite (if configured in the database module)
- Pydantic
- Uvicorn

## Order Status Flow

```text
Preparing
    ↓
Picked Up
    ↓
In Transit
    ↓
Delivered
```

## Project Structure

```text
Dabbewala_project/
│
├── routes/
│   ├── __init__.py
│   ├── orders.py
│   └── stats.py
│
├── database.py
├── main.py
├── models.py
├── requirements.txt
├── .gitignore
└── README.md
```

## API Functionalities

### 1. Order Management
Create and manage food delivery orders through the order management routes.

### 2. Order Status Updates
Update order progress as it moves through the delivery lifecycle.

### 3. Multi-Parameter Filtering
Retrieve orders based on supported filtering parameters.

### 4. Daily Statistics
Access daily order summaries through the statistics routes.

## Installation and Execution

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Dabbewala_project
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

### 6. Access API documentation

Open the following URL:

```text
http://127.0.0.1:8000/docs
```

## Key Concepts Implemented

- RESTful API development
- FastAPI application and router structure
- Order lifecycle management
- Status transitions
- Multi-parameter filtering
- Database integration
- Modular application design
- API documentation using Swagger UI

## Future Enhancements

- Customer and delivery staff authentication
- Real-time delivery tracking
- Notifications for status changes
- Automated API testing
- Cloud deployment

## Author

**Aman Abhishek**
