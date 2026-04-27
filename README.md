# Inventory API

A simple Flask-based Inventory API used to manage food products and other items.  
It supports CRUD operations and fetches product details using barcodes from an external API.

## Features

The API allows you to:

- View all items
- Add a new item
- Get a single item by ID
- Update an existing item
- Delete an item
- Fetch product details using a barcode

## Project Structure

```bash
inventory-api/
│
├── app.py
├── cli.py
├── requirements.txt
├── README.md
│
├── services/
│   └── external_api.py
│
└── tests/
    └── test_app.py
```

## Setup Instructions

### Clone the repository

```bash
git clone https://github.com/khal756/inventory-api.git
cd inventory-api
```

### Create a virtual environment

```bash
python3 -m venv venv
```

### Activate virtual environment

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask server:

```bash
python app.py
```

App runs at:

```bash
http://127.0.0.1:5000
```

## Running the CLI

Open another terminal while the server is running:

```bash
python cli.py
```

## Running Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /items | Get all items |
| POST | /items | Add a new item |
| GET | /items/<id> | Get one item |
| PATCH | /items/<id> | Update item |
| DELETE | /items/<id> | Delete item |
| GET | /fetch/<barcode> | Fetch barcode product details |

## Example POST Request

```json
{
  "name": "Pilau",
  "price": 200
}
```

## Push to GitHub

```bash
git init
git add .
git commit -m "Added README"
git branch -M main
git remote add origin https://github.com/khal756/inventory-api.git
git push -u origin main
```

## Notes

- Data is stored in memory and resets when the server restarts.
- External API requires internet access.
- CLI is optional but useful for testing.

## Future Improvements

- Add a database
- Add authentication
- Deploy the API online