'''TASK F:

Yagona string argumentga ega findDoublers nomli function tuzing
Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa
true yokida false natija qaytarsin.'''


def findDoublers(text):
    seen = set()

    for letter in text:
        if letter in seen:
            return True
        seen.add(letter)

    return False


print(findDoublers("hello"))
