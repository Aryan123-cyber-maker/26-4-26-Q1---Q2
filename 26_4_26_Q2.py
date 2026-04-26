friends = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B", "E"],
    "E": ["D"]
}

def find_all_people(start):
    visited = set()
    def dfs(person):
        if person in visited:
            return
        print(person,end = " ")
        visited.add(person)
        for i in friends[person]:
            dfs(i)
    dfs(start)

find_all_people("A")
