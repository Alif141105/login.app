import json
import re
from typing import List
from models.student import Student

class ValidationError(Exception):
    pass

class StudentManager:
    def __init__(self):
        self.students: List[Student] = []

    def validate(self, student: Student):
        if not re.match(r"^\d{8,12}$", student.nim):
            raise ValidationError("NIM harus 8–12 digit angka")
        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", student.email):
            raise ValidationError("Format email tidak valid")

    def add(self, student: Student):
        self.validate(student)
        self.students.append(student)

    def update(self, index: int, student: Student):
        self.validate(student)
        self.students[index] = student

    def delete(self, index: int):
        del self.students[index]

    def save(self, path: str):
        with open(path, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=2)

    def load(self, path: str):
        with open(path) as f:
            data = json.load(f)
        self.students = [Student.from_dict(d) for d in data]

    # SEARCH
    def linear_search(self, key):
        return [i for i, s in enumerate(self.students) if key in s.nim]

    def sequential_search(self, key):
        return [i for i, s in enumerate(self.students) if key.lower() in s.name.lower()]

    def binary_search(self, key):
        self.merge_sort()
        low, high = 0, len(self.students) - 1
        while low <= high:
            mid = (low + high) // 2
            if self.students[mid].nim == key:
                return mid
            elif key < self.students[mid].nim:
                high = mid - 1
            else:
                low = mid + 1
        return None

    # SORT
    def insertion_sort(self, key="NIM", reverse=False):
        def get_val(s):
            return s.nim if key == "NIM" else s.name.lower()

        for i in range(1, len(self.students)):
            current = self.students[i]
            j = i - 1

            while j >= 0 and (
                get_val(current) < get_val(self.students[j])
                if not reverse
                else get_val(current) > get_val(self.students[j])
            ):
                self.students[j + 1] = self.students[j]
                j -= 1

            self.students[j + 1] = current

    def merge_sort(self, key="NIM", reverse=False):
        def get_val(s):
            return s.nim if key == "NIM" else s.name.lower()

        def merge(left, right):
            result = []
            while left and right:
                if (get_val(left[0]) <= get_val(right[0])) ^ reverse:
                    result.append(left.pop(0))
                else:
                    result.append(right.pop(0))
            return result + left + right

        def sort(arr):
            if len(arr) <= 1:
                return arr
            mid = len(arr) // 2
            return merge(sort(arr[:mid]), sort(arr[mid:]))

        self.students = sort(self.students)
        self.save("students.json")
  