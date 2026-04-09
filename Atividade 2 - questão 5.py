a = b = c = 0

while True:
    v = int(input("Voto (1-A, 2-B, 3-C,0 sai):"))

    if v == 0:
        break
    elif v == 1:
        a += 1
    elif v == 2:
        b += 1
    elif v == 3:
        c += 1

total = a + b + c

print("A:", a)
print("B", b) 
print("C", c)
print("Total dos votos", total)

if a > b and a > c:
    print("vencedor: A")
elif b > a and b > c:
    print("Vencedor : B")
elif c > a and c > b:
    print("Vencedor : C")
else:
    print("Empate")




# print("\n=== RESULTADO FINAL ===")

# for numero, total in votos.items():
#     print(f"Candidato {numero}: {total} votos")
