from datetime import datetime

class Student:
    def __init__(self, nim, name, email, jurusan, created_at=None):
        self._nim = nim
        self._name = name
        self._email = email
        self._jurusan = jurusan
        self.created_at = created_at or datetime.now()

    # ===== NIM =====
    @property
    def nim(self):
        return self._nim

    @nim.setter
    def nim(self, value):
        self._nim = value

    # ===== NAME =====
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    # ===== EMAIL =====
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    # ===== JURUSAN =====
    @property
    def jurusan(self):
        return self._jurusan

    @jurusan.setter
    def jurusan(self, value):
        self._jurusan = value

    # ===== JSON =====
    def to_dict(self):
        return {
            "nim": self._nim,
            "name": self._name,
            "email": self._email,
            "jurusan": self._jurusan,
            "created_at": self.created_at.isoformat()
        }

    @staticmethod
    def from_dict(d):
        from datetime import datetime
        return Student(
            d["nim"],
            d["name"],
            d["email"],
            d["jurusan"],
            datetime.fromisoformat(d["created_at"])
        )
