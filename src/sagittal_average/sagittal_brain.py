from argparse import ArgumentParser, ArgumentDefaultsHelpFormatter
import csv
import numpy as np


def run_averages(file_input, file_output):
    """
    Calculates the average through the coronal planes
    The input file should has as many columns as coronal planes
    The rows are intersections of the sagittal/horizontal planes

    The result is the average for each sagittal/horizontal plane (rows)
    """

    # Reads the input CSV file and returns it as a numpy array.
    file_input = np.genfromtxt(file_input, delimiter=',', skip_header=0)

    # Calculates the averages through the sagittal/horizontal planes
    # and makes it as a row vector
    averages = file_input.mean(axis=0)[np.newaxis, :]

    # Writes the result to an output CSV file."""
    np.savetxt(file_output, averages, delimiter=',', fmt='%.6f')


if __name__ == "__main__":
    parser = ArgumentParser(description="Calculates the average for each sagittal-horizontal plane.",
                            formatter_class=ArgumentDefaultsHelpFormatter)
    parser.add_argument('file_input', nargs='?', default="brain_sample.csv",
                        help="Input CSV file with the results from scikit-brain binning algorithm.")
    parser.add_argument('--file_output', '-o', default="brain_average.csv",
                        help="Name of the output CSV file.")
    arguments = parser.parse_args()

    run_averages(arguments.file_input, arguments.file_output)
