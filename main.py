# 1
royxat = ["hi", "hello", "world", "python"]
juft_uzun = [i for i in royxat if len(i) % 2 == 0]
print(juft_uzun)


# 2
royxat = ["java", "python", "javascript", "c++"]
uzun_python = [i for i in royxat if len(i) > len("python")]
print(uzun_python)


# 3
royxat = ["python", "java", "kotlin", "go"]
n_bilan = [i for i in royxat if i.endswith("n")]
print(n_bilan)


# 4
royxat = ["abc1", "hello", "test2", "world"]
raqam_bor = [i for i in royxat if any(c.isdigit() for c in i)]
print(raqam_bor)


# 5
royxat = ["abc", "123", "hello1", "world"]
harflar = [i for i in royxat if i.isalpha()]
print(harflar)
