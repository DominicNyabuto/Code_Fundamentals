import builtins, inspect

name_of_built_in_classes = [
    name for name, obj in vars(builtins).items()
    if inspect.isclass(obj)
]
print(name_of_built_in_classes)
