# How to work in this repository

This repository follows the repo-factory structure. Follow the rules below exactly; `factory validate` enforces them and its error messages say what to fix.

## The rules

1. **Everything is an object.** All code lives in `objects/<name>/`. An object has
   fields (what it stores) and operations (what you can do with it).
2. **`changes/` is the source of truth.** Every change to the project starts as one
   file in `changes/`. It lists the objects it relies on (`fix`) and the objects
   it edits (`change`). Merged change files are never edited.
3. **The factory writes the shape.** `object.yaml`, `generated/`, `migrations/`,
   `conftest.py` and the `__init__.py` files are produced by `factory apply`.
   Never edit them by hand.
4. **You write the behaviour.** One file per operation in `operations/<name>.py`,
   with its tests in `tests/<name>_test.py`. You may only touch the files of
   operations your change file declares.
5. **Objects talk through their public interface.** `from objects import board`,
   then `board.get(db, id)`, and only for objects listed under `uses`.

## Working on a change

```
factory new-change sticker-due-date   # new branch + changes/NNNN-sticker-due-date.yaml
# fill in the change file
factory apply                         # writes the shape, creates stubs for new operations
# write the operation bodies and their tests
factory validate                      # the same checks CI runs
```

Operations you can use in a change file: add_object, remove_object, add_field, remove_field, add_operation, change_operation, remove_operation, add_uses, remove_uses, change_internal.
Full reference: https://github.com/RatarovDaniil/repo-factory/blob/v0.1.0/docs/rules.md

## When validation fails

- `derived`: run `factory apply`; never hand-edit generated files.
- `confined`: you touched a file your change file does not declare. Declare it (`change_operation`, `change_internal`) or revert the edit.
- `imports`: add `add_uses` to the change file, or import through the public interface.
- A bug in merged behaviour is fixed with a new change file, never by editing an old one.
