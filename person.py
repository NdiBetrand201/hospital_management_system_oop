class Person:
    """Base class for all people in the hospital system"""
    def __init__(self, person_id: str, name: str, age: int, gender: str, contact: str):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.gender = gender
        self.contact = contact
    
    def get_info(self) -> dict:
        return {
            'id': self.person_id,
            'name': self.name,
            'age': self.age,
            'gender': self.gender,
            'contact': self.contact
        }
