# Завдання 1

class AdvancedCalculator:
    def __init__(self, precision=2):
        self.precision = precision

    def calculate(self, calc_type, *args, **kwargs):

        if calc_type == "add":
            result = self._add_numbers(*args)

        elif calc_type == "multiply":
            result = self._multiply_numbers(*args)

        elif calc_type == "power":
            exponent = kwargs.get("exponent", 2)
            result = self._power_operation(args[0], exponent)

        elif calc_type == "statistics":
            stat_operation = kwargs.get("operation", "mean")
            result = self._statistics(*args, operation=stat_operation)

        else:
            return "Невідома операція"

        return self.format_result(result)

    def _add_numbers(self, *numbers):

        if not self.validate_numbers(*numbers):
            return 0

        return sum(numbers)

    def _multiply_numbers(self, *numbers):

        if not self.validate_numbers(*numbers):
            return 0

        result = 1

        for number in numbers:
            result *= number

        return result

    def _power_operation(self, base, exponent=2):

        if not self.validate_numbers(base, exponent):
            return 0

        return base ** exponent

    def _statistics(self, *numbers, operation="mean"):

        if not self.validate_numbers(*numbers):
            return 0

        if len(numbers) == 0:
            return 0

        if operation == "mean":
            return sum(numbers) / len(numbers)

        elif operation == "min":
            return min(numbers)

        elif operation == "max":
            return max(numbers)

        elif operation == "median":

            sorted_numbers = sorted(numbers)
            middle = len(sorted_numbers) // 2

            if len(sorted_numbers) % 2 == 1:
                return sorted_numbers[middle]

            else:
                return (
                    sorted_numbers[middle - 1] +
                    sorted_numbers[middle]
                ) / 2

        return 0

    @staticmethod
    def validate_numbers(*args):

        for number in args:

            if not isinstance(number, (int, float)):
                return False

        return True

    def format_result(self, result):

        if isinstance(result, float):
            return round(result, self.precision)

        return result


# Тестування завдання 1

calc = AdvancedCalculator(precision=3)

print(calc.calculate("add", 1, 2, 3, 4, 5))
print(calc.calculate("multiply", 2, 3, 4))
print(calc.calculate("power", 2, exponent=3))
print(calc.calculate("statistics", 1, 2, 3, 4, 5, operation="median"))



# Завдання 2

class Book:

    def __init__(self, title, author, year, genre):

        self.title = title
        self.author = author
        self.year = year
        self.genre = genre

    def __str__(self):

        return f"{self.title} - {self.author}, {self.year}, {self.genre}"


class BookIterator:

    def __init__(self, books, filter_by=None, filter_value=None):

        self.books = books
        self.filter_by = filter_by
        self.filter_value = filter_value
        self.index = 0

    def __iter__(self):

        return self

    def __next__(self):

        while self.index < len(self.books):

            book = self.books[self.index]
            self.index += 1

            if self.filter_by is None:
                return book

            if (
                self.filter_by == "author" and
                book.author == self.filter_value
            ):
                return book

            if (
                self.filter_by == "year" and
                book.year == self.filter_value
            ):
                return book

            if (
                self.filter_by == "genre" and
                book.genre == self.filter_value
            ):
                return book

        raise StopIteration


class BookCollection:

    def __init__(self):

        self.books = []

    def add_book(self, book):

        self.books.append(book)

    def __len__(self):

        return len(self.books)

    def __iter__(self):

        return BookIterator(self.books)

    def by_author(self, author):

        return BookIterator(
            self.books,
            "author",
            author
        )

    def by_year(self, year):

        return BookIterator(
            self.books,
            "year",
            year
        )

    def by_genre(self, genre):

        return BookIterator(
            self.books,
            "genre",
            genre
        )


# Тестування завдання 2

collection = BookCollection()

collection.add_book(
    Book("1984", "Orwell", 1949, "Dystopia")
)

collection.add_book(
    Book("Brave New World", "Huxley", 1932, "Dystopia")
)

collection.add_book(
    Book("Dune", "Herbert", 1965, "Sci-Fi")
)

print("\nВсі книги:")

for book in collection:
    print(book)

print("\nКниги жанру Dystopia:")

for book in collection.by_genre("Dystopia"):
    print(book)