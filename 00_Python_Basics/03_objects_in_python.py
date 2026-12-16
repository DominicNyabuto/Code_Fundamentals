# import builtins, inspect
#
# name_of_built_in_classes = [
#     name for name, obj in vars(builtins).items()
#     if inspect.isclass(obj)
# ]
# print(name_of_built_in_classes)

# temperature = 98.6
# print(temperature)   # Output: 98.6
#
# original = temperature
# print(original)
#

temp_list = [98.6, 99.1]
original = temp_list      # Both point to the exact same list

original.append(100.4)    # Mutates the list in place
