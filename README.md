# cidr-plan

IPv4 CIDR subnet inspector with network, broadcast, usable range and address-count reporting.

## Requirements
Python 3.9 or newer. Uses only the Python standard library.

## Run
```bash
python3 main.py --help
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Development
The core logic is kept in `main.py` so it can also be imported by other Python scripts. Invalid input is reported instead of being silently accepted.

## License
MIT.
