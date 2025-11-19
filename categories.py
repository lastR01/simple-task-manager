class CategoryManager:
    def __init__(self):
        self.categories = []

    def add_category(self, category_name):
        self.categories.append(category_name)
        print(f"Категория {category_name} добавлена!")

    def show_category(self):
        if not self.categories:
            print("Нет доступных категорий")
            return

        print("Доступные категории:")
        for i, category in enumerate(self.categories):
            print(f"{i}. {category}")