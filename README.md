Inventory API

This is a simple Flask-based Inventory API used to manage items such as food products. It allows you to view, add, update, and delete items. It also includes a feature that fetches product details using a barcode from an external API.

The project also has a small command-line interface (CLI) that lets you interact with the API from the terminal.

Features

The API allows you to:
- View all items
- Add a new item
- Get a single item by ID
- Update an existing item
- Delete an item
- Fetch product details using a barcode

Project Structure

app.py – main Flask application
cli.py – command-line interface
services/external_api.py – handles external API requests
tests/test_app.py – contains basic tests
requirements.txt – project dependencies
README.md – project documentation

Setup Instructions

First, clone the repository:

git clone https://github.com/khal756/inventory-api.git

Then go into the project folder:

cd inventory-api

Create a virtual environment:

python3 -m venv venv

Activate it:

source venv/bin/activate

Install the required packages:

pip install -r requirements.txt

Running the Application

To start the Flask server, run:

python app.py

The app will run on http://127.0.0.1:5000

Running the CLI

Open another terminal while the server is running and run:

python cli.py

You can then choose options to view or add items.

Running Tests

To run tests, use:

pytest

API Endpoints

GET /items – returns all items
POST /items – adds a new item
GET /items/<id> – returns a specific item
PATCH /items/<id> – updates an item
DELETE /items/<id> – deletes an item
GET /fetch/<barcode> – fetches product details from external API

Example of POST request body:

{
  "name": "Pilau",
  "price": 200
}

Pushing to GitHub

git init
git add .
git commit -m "added a read me"
git branch -M main
git remote add origin https://github.com/khal756/inventory-api.git
git push -u origin main

Notes

The data is stored in memory, so it resets when the server restarts.
The external API requires an internet connection to work.
The CLI is optional but useful for testing the API.