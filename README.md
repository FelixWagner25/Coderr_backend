# Coderr backend

Coderr is a backend for a freelancer development platform. Business users provide offers with three different scopes: basic, standard and premium. Customers place orders related to one of the offers' scope and evaluate and rate the business user's service with a review. Coderr also offers aggregated statistics across the whole platform regarding number of business users, offers, reviews and the average rating on its landing page.

## Features

- User registration and login with token authentication,
- Profiles: retrieving, updating and listing of business and customer profiles,
- Offers: creation by business users with three different scopes: basic, standard and premium. Paginated listing with filtering, search and ordering,
- Orders: creation by customers based on one offer scope. Updating of order status by business users. Aggregation of statistics of order count and completed order count by business user,
- Reviews: creation by customers related to one business user,
- Base info: platform statistics on review count, average rating, business profile count and offer count.

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/FelixWagner25/Coderr_backend.git
cd Coderr_backend
```

### 2. Create and activate a virtual environment

**Windows (CMD):**

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply model migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/api/`.

## License

This project is intended for educational purposes only. You are welcome to view and explore the code, but redistribution and commercial use is not permitted.
