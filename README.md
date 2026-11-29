# probe-service

Small self-contained Python service used as a review target.

Layout:

- `src/` — service code (`textstats`, `util`, `health`)
- `tests/` — unittest suite

## Running the tests

```
python -m unittest discover -s tests -v
# or
python -m pytest -q tests
```
