# Using fetchtool

fetchtool is a robust, seamless way to download reports. You can simply run it and it just works.

## Steps

1. Set your API key:

   ```bash
   $ export FETCHTOOL_API_KEY=<your-key>
   ```

2. Run the tool, saving to the default folder `/tmp/out`:

   ```bash
   $ python src/fetchtool.py sales --out ./reports --format xml
   ```

3. Open the file. Note that it will be saved as `sales.xml`.

## Options

- `--out`: where to save the file.
- `--format`: `csv`, `json` or `xml`.
