import re

emails = [
    "abc@gmail.com",
    "123tt*@xyz.com",
    "good@uk.in",
    "nasa@usa12.space",
    "no-reply@domain.in",
    "ramhanuman@saketa.lok",
    "ruhi.mohan@exter123.com",
    "fake@fake123.com"
]

#   The email must have address@domain.extension format type

#  The address part can only contains letters, digits, dashes, and underscores [a-z], [A-
# Z], [0-9], [_-]

#  The domain can only have letters and digits [a-z], [A-Z], [0-9]
#  The extension can only contains letters [a-Z], [A-Z]. The minimum length of extension
# can be 2 and maximum length can be 3.
# emails = [abc@gmail.com, nasa@usa12.space, no-reply@domain.in,ramhanuman@saketa.lok]
answer =[]

pattern = r"\w+_*-*\w*@\w+\.[a-zA-Z]{2,5}"
for string in emails:
    result = re.fullmatch(pattern, string)
    if result:
        answer.append(string)

print(answer)