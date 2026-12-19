def calculer_moyenne(notes):
    total = 0
    for note in notes:
        total = total + note
    return total / len(notes)

print(calculer_moyenne([14, 8, 11, 6]))
print(calculer_moyenne([12, 15, 9]))