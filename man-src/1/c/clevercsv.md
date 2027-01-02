---
title: "clevercsv(1)"
name: "clevercsv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevercsv/"
description: "clevercsv – CleverCSV command line tool"
---

<p>clevercsv – CleverCSV command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>clevercsv [-h | --help] [-V | --version] [-v | --verbose] &lt;command ...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>CleverCSV is a Python library and command line tool for dealing with messy CSV files. It consists of a number of commands that can be used to analyze, explore, or standardize a messy CSV file.</p>
<p>Further help and documentation can be found online at https://github.com/alan-turing-institute/CleverCSV or https://clevercsv.readthedocs.io</p> <h2>OPTIONS</h2>

<p>-h, --help</p>
<p>show this help message and exit</p>
<p>-V, --version</p>
<p>Show version and exit</p>
<p>-v, --verbose</p>
<p>Enable verbose mode</p> <h2>COMMANDS</h2>
<p>The following commands are available in CleverCSV:</p>
<p>clevercsv-code(1)</p>
<p>Generate Python code to import a given CSV file</p>
<p>clevercsv-detect(1)</p>
<p>Detect the dialect of a CSV file</p>
<p>clevercsv-explore(1)</p>
<p>Infer the dialect and open the file in an interactive Python session</p>
<p>clevercsv-standardize(1)</p>
<p>Convert a messy CSV file to one that follows RFC-4180</p>
<p>clevercsv-view(1)</p>
<p>Detect the dialect and open the CSV file using TabView</p> <h2>AUTHORS</h2>
<p>The CleverCSV package was originally written by Gerrit van den Burg and came out of scientific research on wrangling messy CSV files by Gerrit van den Burg, Alfredo Nazabal, and Charles Sutton. This research was conducted at and supported by The Alan Turing Institute. CleverCSV has since benefitted from a number of open-source contributors on GitHub.</p> <h2>REPORTING BUGS</h2>
<p>If you encounter an issue in CleverCSV, please open an issue or submit a pull request at https://github.com/alan-turing-institute/CleverCSV. Please don't hesitate, you're helping to make this project better for everyone!</p> <h2>NOTES</h2>
<p><b>1. </b>CleverCSV GitHub repository <br/> https://github.com/alan-turing-institute/CleverCSV</p>
<p><b>2. </b>CleverCSV documentation <br/> https://clevercsv.readthedocs.io</p>
<p><b>3. </b>Wrangling Messy CSV Files by Detecting Row and Type Patterns <br/> https://gertjanvandenburg.com/papers/VandenBurg_Nazabal_Sutton_-_Wrangling_Messy_CSV_Files_by_Detecting_Row_and_Type_Patterns_2019.pdf</p>
