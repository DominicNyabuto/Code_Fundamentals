# import builtins, inspect
#
# name_of_built_in_classes = [
#     name for name, obj in vars(builtins).items()
#     if inspect.isclass(obj)
# ]
# print(name_of_built_in_classes)

temperature = 98.6
print(temperature)   # Output: 98.6

original = temperature
print(original)
temperature = temperature + 10
print(f"Temperature is {temperature} and Original is also {original}")
