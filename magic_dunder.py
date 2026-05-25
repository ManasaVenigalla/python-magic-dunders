class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    
    def __str__(self):
        return f"Title of book is {self.title} by author {self.author}"

    def __len__(self):
        return len(self.title)

e=Book("The Untamed","Lin yee")
# e.__str__()
# print(e.__len__())
print(e)
print(len(e))