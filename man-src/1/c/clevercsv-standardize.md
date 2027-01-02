---
title: "clevercsv-standardize(1)"
name: "clevercsv-standardize"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevercsv-standardize/"
description: "clevercsv-standardize – Convert a CSV file to one that conforms to RFC-4180"
---

<p>clevercsv-standardize – Convert a CSV file to one that conforms to RFC-4180</p> <h2>SYNOPSIS</h2>
<pre><code>clevercsv standardize [-e ENCODING | --encoding=ENCODING]
                      [-E TARGET_ENCODING | --target-encoding=TARGET_ENCODING]
                      [-i | --in-place] [-n NUM_CHARS | --num-chars=NUM_CHARS]
                      [-o OUTPUT | --output=OUTPUT] [-t | --transpose]
                      &lt;path [path ...]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The standardize command can be used to convert a non-standard CSVfile to the standard RFC-4180 format [1]. When using the --in-place option, the return code of CleverCSV can be used to check whether a file was altered or not. The return codewill be 2 when the file was altered and 0 otherwise.</p>
<p>[1]: https://tools.ietf.org/html/rfc4180</p> <h2>OPTIONS</h2>

<p>-h, --help</p>
<p>show this help message and exit</p>
<p>-e, --encoding</p>
<p>The file encoding of the given CSV file is automatically detected using chardet. While chardet is incredibly accurate, it is not perfect. In the rare cases that it makes a mistake in detecting the file encoding, you can override the encoding by providing it through this flag. For this command, the provided encoding will also be used for the output file(s). When only one encoding is given, it will be used for all files given on the command line. When multiple encodings are given, the number must correspond to the number of files provided as input.</p>
<p>-E, --target-encoding</p>
<p>If omited, the output file encoding while be the same as that of the original file.</p>
<p>-i, --in-place</p>
<p>Standardize and overwrite the input file(s)</p>
<p>-n, --num-chars</p>
<p>On large CSV files, dialect detection can sometimes be a bit slow due to the large number of possible dialects to consider. To alleviate this, you can limit the number of characters to use for detection.</p><p>One aspect to keep in mind is that CleverCSV may need to read a specific number of characters to be able to correctly infer the dialect. For example, in the ``imdb.csv`` file in the GitHub repository, the correct dialect can only be found after at least 66 lines of the file are read. Therefore, if there is availability to run CleverCSV on the entire file, that is generally recommended.</p> <p>-o, --output</p>
<p>The output files to write the standardized input files to. The order of the input files and the order of the output files should match if this option is used with more than one input file.</p>
<p>-t, --transpose</p>
<p>Transpose the columns of the input file(s) before writing</p>
<p>&lt;path&gt;</p>
<p>Path to one or more CSV file(s)</p> <h2>CLEVERCSV</h2>
<p>Part of the CleverCSV suite</p>
