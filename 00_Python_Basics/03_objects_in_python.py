import builtins, inspect

name_of_built_in_classes = [
    name for name, obj in vars(builtins).items()
    if inspect.isClass(obj)
]
print(name_of_built_in_classes)
