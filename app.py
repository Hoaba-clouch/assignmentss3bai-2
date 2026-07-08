from flask import Flask, jsonify

app = Flask(__name__)

# Dữ liệu sách mẫu
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Data Science with Python",
        "author": "Le Thi C",
        "category": "data science",
        "year": 2023,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Introduction to Algorithms",
        "author": "Thomas H. Cormen",
        "category": "computer science",
        "year": 2009,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "software engineering",
        "year": 2008,
        "is_available": True
    }
]

@app.route('/books/available', methods=['GET'])
def get_available_books():
    """
    API endpoint để lấy danh sách sách còn có thể mượn.
    Sử dụng list comprehension để lọc sách có 'is_available' == True.
    """
    available_books = [book for book in books if book["is_available"] == True]
    return jsonify(available_books)

@app.route('/books/borrowed', methods=['GET'])
def get_borrowed_books():
    """
    API endpoint để lấy danh sách sách đang được mượn.
    Sử dụng list comprehension để lọc sách có 'is_available' == False.
    """
    borrowed_books = [book for book in books if book["is_available"] == False]
    return jsonify(borrowed_books)

if __name__ == '__main__':
    # Chạy ứng dụng Flask ở chế độ debug
    # Chỉ nên dùng debug=True khi phát triển, không nên dùng trong môi trường production
    app.run(debug=True)