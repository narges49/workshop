#سوال1

class Course:

    def __init__(self, title, instructor, capacity):
        self.title = title
        self.instructor = instructor
        self.capacity = capacity
        self.students = []

    def enroll(self, name):
        if name in self.students:
            print("این دانشجو قبلا ثبت نام کرده است")
        elif len(self.students) >= self.capacity:
            print("ظرفیت دوره تکمیل شده است")
        else:
            self.students.append(name)
            print(name + " با موفقیت ثبت نام شد")

    def get_status(self):
        count = len(self.students)
        remain = self.capacity - count
        percent = (count / self.capacity) * 100
        return {
            "تعداد ثبت نام شده": count,
            "ظرفیت باقی مانده": remain,
            "درصد تکمیل": percent
        }

    def __str__(self):
        return ("دوره " + self.title + " | مدرس: " + self.instructor +
                " | ثبت نام شده: " + str(len(self.students)))

    def __gt__(self, other):
        return len(self.students) > len(other.students)


# تست
course1 = Course("پایتون", "استاد احمدی", 10)
course2 = Course("جاوا", "استاد رضایی", 10)

course1.enroll("علی")
course1.enroll("رضا")
course1.enroll("علی")      
course2.enroll("مریم")

print(course1)
print(course2)
print("وضعیت دوره ۱:", course1.get_status())

print("آیا دوره ۱ بزرگتر از دوره ۲ است؟")
print(course1 > course2)


# سوال 2

def save_notes(notes):
    try:
        with open("notes.txt", "w") as f:
            for note in notes:
                f.write(note + "\n")
        print("یادداشت‌ها ذخیره شد")
    except Exception as e:
        print("خطا در ذخیره فایل:", e)


def read_notes():
    try:
        with open("notes.txt", "r") as f:
            line_number = 1
            for line in f:
                print(str(line_number) + ": " + line.strip())
                line_number = line_number + 1
    except FileNotFoundError:
        print("فایل notes.txt پیدا نشد")
    except Exception as e:
        print("خطا در خواندن فایل:", e)


# تست
my_notes = ["خرید نان", "تمرین کدنویسی", "تماس با دوست"]
save_notes(my_notes)
read_notes()