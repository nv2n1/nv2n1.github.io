---
title: "clevercsv-view(1)"
name: "clevercsv-view"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevercsv-view/"
description: "clevercsv-view – View the CSV file on the command line using TabView"
---

<p>clevercsv-view – View the CSV file on the command line using TabView</p> <h2>SYNOPSIS</h2>
<pre><code>clevercsv view [-e ENCODING | --encoding=ENCODING]
               [-n NUM_CHARS | --num-chars=NUM_CHARS] [-t | --transpose] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The view command is useful to quickly inspect a messy CSV file on the command line.</p> <h2>OPTIONS</h2>

<p>-h, --help</p>
<p>show this help message and exit</p>
<p>-e, --encoding</p>
<p>The file encoding of the given CSV file is automatically detected using chardet. While chardet is incredibly accurate, it is not perfect. In the rare cases that it makes a mistake in detecting the file encoding, you can override the encoding by providing it through this flag. Moreover, when you have a number of CSV files with a known file encoding, you can use this option to speed up the code generation process.</p>
<p>-n, --num-chars</p>
<p>On large CSV files, dialect detection can sometimes be a bit slow due to the large number of possible dialects to consider. To alleviate this, you can limit the number of characters to use for detection.</p><p>One aspect to keep in mind is that CleverCSV may need to read a specific number of characters to be able to correctly infer the dialect. For example, in the ``imdb.csv`` file in the GitHub repository, the correct dialect can only be found after at least 66 lines of the file are read. Therefore, if there is availability to run CleverCSV on the entire file, that is generally recommended.</p> <p>-t, --transpose</p>
<p>Transpose the columns of the input file before viewing</p>
<p>&lt;path&gt;</p>
<p>Path to the CSV file</p> <h2>CLEVERCSV</h2>
<p>Part of the CleverCSV suite</p>
