import re

s = (input().lower()) # чтобы было легче сравнивать, приводим к общему регистру
s = re.sub(r"[^a-zа-яё]", "", s)

def main(s):
    for i in range((len(s)+1) // 2):
        if s[i] != s[len(s) - i - 1]:
            return False
    return True

print(main(s))


