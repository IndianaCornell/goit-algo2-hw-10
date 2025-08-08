# Визначення класу
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = []

    def __repr__(self):
        return f"{self.first_name} {self.last_name}, {self.age} років, email: {self.email}, викладає: {', '.join(self.assigned_subjects)}"

def create_schedule(subjects, teachers):

    remaining_subjects = set(subjects)
    schedule = []
    
    while remaining_subjects:
        best_teacher = None
        max_subjects_covered = 0
        
        for teacher in teachers:
            can_teach = remaining_subjects & teacher.can_teach_subjects
            if len(can_teach) > max_subjects_covered:
                best_teacher = teacher
                max_subjects_covered = len(can_teach)
            elif len(can_teach) == max_subjects_covered:
                if best_teacher is None or teacher.age < best_teacher.age:
                    best_teacher = teacher

        if best_teacher is None:
            return None  


        can_teach = remaining_subjects & best_teacher.can_teach_subjects
        best_teacher.assigned_subjects.extend(can_teach)
        remaining_subjects -= can_teach
        schedule.append(best_teacher)

    return schedule

if __name__ == '__main__':
    subjects = {'Література', 'Історія', 'Математика', 'Фізика', 'Географія'}

    teachers = [
        Teacher("Ігор", "Козак", 40, "i.kozak@example.com", {'Математика', 'Фізика'}),
        Teacher("Тетяна", "Сидоренко", 33, "t.sydorenko@example.com", {'Література', 'Історія'}),
        Teacher("Петро", "Мельник", 45, "p.melnyk@example.com", {'Географія', 'Математика'}),
        Teacher("Олена", "Василенко", 29, "o.vasylenko@example.com", {'Історія', 'Географія'}),
        Teacher("Андрій", "Шевчук", 50, "a.shevchuk@example.com", {'Література'}),
        Teacher("Марина", "Пономаренко", 38, "m.ponomarenko@example.com", {'Фізика', 'Історія'})
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
