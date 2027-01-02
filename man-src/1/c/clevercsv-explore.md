---
title: "clevercsv-explore(1)"
name: "clevercsv-explore"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevercsv-explore/"
description: "clevercsv-explore – Explore the CSV file in an interactive Python shell"
---

<p>clevercsv-explore – Explore the CSV file in an interactive Python shell</p> <h2>SYNOPSIS</h2>
<pre><code>clevercsv explore [-e ENCODING | --encoding=ENCODING]
                  [-n NUM_CHARS | --num-chars=NUM_CHARS] [-p | --pandas] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The explore command allows you to quickly explore a CSV file in an interactive Python shell. This command detects the dialect of the CSV file and drops you into a Python interactive shell (REPL), with the CSV file already loaded. Simply run:</p>

<p>clevercsv explore FILE</p>
<p>to start working with the file loaded as a list of lists. Alternatively, you can run:</p>

<p>clevercsv explore -p FILE</p>
<p>to read the file as a Pandas dataframe.</p> <h2>OPTIONS</h2>

<p>-h, --help</p>
<p>show this help message and exit</p>
<p>-e, --encoding</p>
<p>The file encoding of the given CSV file is automatically detected using chardet. While chardet is incredibly accurate, it is not perfect. In the rare cases that it makes a mistake in detecting the file encoding, you can override the encoding by providing it through this flag. Moreover, when you have a number of CSV files with a known file encoding, you can use this option to speed up the code generation process.</p>
<p>-n, --num-chars</p>
<p>On large CSV files, dialect detection can sometimes be a bit slow due to the large number of possible dialects to consider. To alleviate this, you can limit the number of characters to use for detection.</p><p>One aspect to keep in mind is that CleverCSV may need to read a specific number of characters to be able to correctly infer the dialect. For example, in the ``imdb.csv`` file in the GitHub repository, the correct dialect can only be found after at least 66 lines of the file are read. Therefore, if there is availability to run CleverCSV on the entire file, that is generally recommended.</p> <p>-p, --pandas</p>
<p>By default, this command imports the CSV file as a list of lists. By enabling this option the script will be written such that the file will be read as a Pandas DataFrame instead.</p>
<p>&lt;path&gt;</p>
<p>Path to the CSV file</p> <h2>CLEVERCSV</h2>
<p>Part of the CleverCSV suite</p>
