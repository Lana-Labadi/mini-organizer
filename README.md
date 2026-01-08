# Organizer

برنامج بلغة Python لإدارة المهام والمصاريف. يمكنك إضافة مهام، متابعة حالتها، إضافة مصاريف وحساب مجموعها، وحفظ البيانات في ملف نصي.

## الاستخدام

```python
from organizer import Organizer, Task, Expense

org = Organizer()

# إضافة مهمة
org.add_task(Task("تنظيف الغرفة"))

# إضافة مصروف
org.add_expense(Expense("قهوة", 2.5, "مشروبات"))

# عرض المهام والمصاريف
org.show_tasks()
org.show_expenses()

# حفظ البيانات
org.save()
