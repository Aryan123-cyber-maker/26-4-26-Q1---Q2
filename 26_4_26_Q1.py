friends = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B"]
}

def count_friends(graph,person):
    if person in graph:
        return len(graph[person])
    else:
        return 0

print(count_friends(friends,"A"))
print(count_friends(friends,"B"))
print(count_friends(friends,"C"))
print(count_friends(friends,"D"))