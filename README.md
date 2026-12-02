# download_speed.py

Measures HTTP download speed: downloads a URL 10 times in a row and prints the
average request time, the total downloaded size and the download speed.

Requires Python 3.8+, no extra packages.

## Usage

```sh
python download_speed.py http://example.com/file.bin 

python download_speed.py <URL> [-n COUNT] [-t TIMEOUT]
```

| Argument          | Description                                         | Default |
|-------------------|-----------------------------------------------------|---------|
| `URL`             | `http://...` or `https://...` | -  |
| `-n`, `--count`   | number of requests                                  | 10      |
| `-t`, `--timeout` | timeout for a single request, in seconds            | 60      |
