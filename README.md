
# Fitness Studio

A simple web API for a fitness studio where people can create classes and book them. Built with Python and FastAPI.


## API Reference

#### Sign up

```http
  POST /signup
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `name` | `string` | **Required**. User's full name |
| `email` | `string` | **Required**. User's email address |
| `password` | `string` | **Required**. User's password |

#### Login

```http
  POST /login
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `username` | `string` | **Required**. User's email |
| `password` | `string` | **Required**. User's password |

#### Get all classes

```http
  GET /classes
```

Returns all upcoming fitness classes.

#### Create class

```http
  POST /classes
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `name` | `string` | **Required**. Class name |
| `dateTime` | `datetime` | **Required**. Class date and time |
| `instructor` | `string` | **Required**. Instructor name |
| `availableSlots` | `integer` | **Required**. Number of available slots |

#### Book a class

```http
  POST /classes/book
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `class_id` | `string` | **Required**. ID of class to book |
| `client_name` | `string` | **Required**. Your name |
| `client_email` | `string` | **Required**. Your email |

#### Get user bookings

```http
  GET /classes/bookings
```

Returns all bookings for the authenticated user.

#### Delete class

```http
  DELETE /classes/{class_id}
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `class_id` | `string` | **Required**. ID of class to delete |

**Note:** Only the user who created the class can delete it.
## Features

- User authentication (signup, login, logout with JWT tokens)
- Class management (create, view, delete classes)
- Class booking system
- User profiles
- Database with SQLAlchemy

## Installation

#### Clone the repository
git clone https://github.com/MohanaMurugesan/Fitness-Studio.git

cd fitness-studio

#### Create a virtual environment
python -m venv venv

#### Activate virtual environment
####  On Windows:
venv\Scripts\activate
#### On macOS/Linux:
source venv/bin/activate

#### Install dependencies
pip install -r requirements.txt

#### Set up environment variables
#### Create a .env file in the root directory
echo JWT_SECRET_KEY=your-secret-key-here > .env
echo JWT_ALGORITHM=HS256 >> .env

#### Run the application
uvicorn main:app --reload