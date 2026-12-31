---
title: "csv2ods(1)"
name: "csv2ods"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2ods/"
description: "csv2ods – Create OpenDocument spreadsheet from comma separated values"
---

<p>csv2ods – Create OpenDocument spreadsheet from comma separated values</p> <h2>SYNOPSIS</h2>
<pre><code>csv2ods -i file.csv -o file.ods</code></pre><h2>DESCRIPTION</h2>
<p>This program reads a file in CSV format - table of columns delimited by commas, tabs or any other character. It then creates a spreadsheet. If a value looks like a number the cell is formatted as a number as well.</p> <h2>OPTIONS</h2>
<p>--version</p>
<p>Show program's version number and exit</p>
<p>-h, --help</p>
<p>Show help message and exit</p>
<p>-i <i>INPUT</i>, --input=<i>INPUT</i></p>
<p>File input in csv.</p>
<p>-o <i>OUTPUT</i>, --output=<i>OUTPUT</i></p>
<p>File output in ods.</p>
<p>-d <i>DELIMITER</i>, --delimiter=<i>DELIMITER</i></p>
<p>Specifies a one-character string to use as the field separator. It defaults to &quot;,&quot;.</p>
<p>-c <i>ENCODING</i>, --encoding=<i>ENCODING</i></p>
<p>Specifies the encoding the file csv. It defaults to utf-8.</p>
<p>-t <i>TABLENAME</i>, --table=<i>TABLENAME</i></p>
<p>The table name in the output file.</p>
<p>-s <i>SKIPINITIALSPACE</i>, --skipinitialspace=<i>SKIPINITIALSPACE</i></p>
<p>Specifies how to interpret whitespace which immediately follows a delimiter. It defaults to False, which means that whitespace immediately following a delimiter is part of the following field.</p>
<p>-l <i>LINETERMINATOR</i>, --lineterminator=<i>LINETERMINATOR</i></p>
<p>Specifies the character sequence which should terminate rows.</p>
<p>-q <i>QUOTING</i>, --quoting=<i>QUOTING</i></p>
<p>It can take on any of the following module constants: 0 = QUOTE_MINIMAL means only when required, for example, when a field contains either the quotechar or the delimiter. 1 = QUOTE_ALL means that quotes are always placed around fields. 2 = QUOTE_NONNUMERIC means that quotes are always placed around fields which do not parse as integers or floating point numbers. 3 = QUOTE_NONE means that quotes are never placed around fields. It defaults is QUOTE_MINIMAL.</p>
<p>-e <i>ESCAPECHAR</i>, --escapechar=<i>ESCAPECHAR</i></p>
<p>Specifies a one-character string used to escape the delimiter when quoting is set to QUOTE_NONE.</p>
<p>-r <i>QUOTECHAR</i>, --quotechar=<i>QUOTECHAR</i></p>
<p>Specifies a one-character string to use as the quoting character. It defaults to &quot;.</p> <h2>EXAMPLE</h2> <pre>csv2ods -i /etc/passwd -o accounts.odt -d:</pre> <h2>AUTHOR</h2>
<p><b>Agustin Henze</b> &lt;agustinhenze at gmail.com&gt;</p>
<p>Original author of csv-ods.py</p>
