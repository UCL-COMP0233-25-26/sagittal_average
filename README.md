# Greetings!

This is a very simple example package used as part of the UCL
[Research Software Engineering with Python](development.rc.ucl.ac.uk/training/engineering) course.

## Installation
You can install the package directly from GitHub:

```bash
pip install git+git://github.com/teresa-su/sagittal_average
```

## Usage
You can use the package with CLI from any directory:

```bash
sagittal_average_run --help
```

To process an input CSV and write the output:

```bash
sagittal_average-run path/to/input.csv -o output.csv
```

You can also use the functionality inside your own Python code:

```python
from sagittal_average import saggital_brain

sagittal_brain.run_averages("brain_sample.csv", "brain_average.csv")
```