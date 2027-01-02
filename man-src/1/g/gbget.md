---
title: "gbget(1)"
name: "gbget"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbget/"
description: "gbget – Basic data extraction and manipulation tool"
---

<p>gbget – Basic data extraction and manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>gbget [options] 'filename[index](C,R)trans'</code></pre><h2>DESCRIPTION</h2>
<p>Print slices of tabular data from files and apply transformations. Data are read from text files with fields separated by space (use option <b>-F</b> to specify a different separator). Inside data file, data-blocks are separated by two empty lines. File can be compressed with zlib (.gz).</p>
<dl> 
<dt>filename</dt> 
<dd>is the input file. If not specified it default to stdin or the last specified filename if any.</dd> 
<dt>index</dt> 
<dd>stands for a data-block index.</dd> 
<dt>index</dt> 
<dd>stands for a data-block index.</dd> 
<dt>C,R</dt> 
<dd>stands for columns and rows spec given as &quot;min:max:skip&quot; to select from &quot;min&quot; to &quot;max&quot; every &quot;skip&quot; steps. If negative min and max are counted from the end. By default all data are printed (&quot;1:-1:1&quot;). If min&gt;max then count is reversed and skip must be negative (<b>-1</b> by default). Different specs are separated by semicolon ';' and considered sequentially.</dd> 
<dt>trans</dt> 
<dd>is a list of transformations applied to selected data: 'd' take the diff of subsequent columns; 'D' remove all rows with at least one Not-A-Number (NAN) entry; 'f' flatten the output piling all columns; 'l' take log of all entries, 'P' print all entries collected as a data-block; 't' transpose the matrix of data; 'z' subtract from the entries in each column their mean; 'Z' replace the entry in each column with their zscore; 'w' divide the entry in each columns by their mean.</dd>
<dd>'&lt;..;..&gt;' functions separated by semicolons in angle brackets can be used for generic data transformation; the function is computed for each row of data. Variables names are 'x' followed by the number of the column and optionally by 'l' and the number of lags. For instance 'x2+x3l1' means the sum of the entries in the 2nd column plus the entries in the 3rd column in the previous row. 'x0' stands for the row number and 'x' is equal to 'x1'</dd> 
 
<dd>'&lt;@..;..&gt;' if the functions specification starts with a '@' the functions are computed recursively along the columns. In this case the number after the 'x' is the relative column counted starting from the one considered at each step.</dd> 
 
<dd>'{...}' a function in curly brackets can be use to select data: only rows that return a non-negative value are retained</dd></dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b></dt> 
<dd>set the input fields separators (default ' \t')</dd> 
<dt><b>-o</b></dt> 
<dd>set the output format (default '%12.6e')</dd> 
<dt><b>-e</b></dt> 
<dd>set the output format for empty fields (default '%13s')</dd> 
<dt><b>-s</b></dt> 
<dd>set the output separation string (default ' ')</dd> 
<dt><b>-t</b></dt> 
<dd>define global transformations applied before each output (default '')</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbget 'file(1:3)ld'</dt> 
<dd>select the first three columns in 'file', take the log and the difference of successive columns;</dd> 
<dt>gbget 'file(2,-10:-1)</dt> 
<dd>&lt;x^2&gt; select the last ten elements of the second' of 'file' and print their squares</dd> 
<dt>gbget '[2]()' '[1]()' &lt; ...</dt> 
<dd>select the second and first data block from the standard input.</dd> 
<dt>gbget 'file(1:3)&lt;x1*x2-x3&gt;'</dt> 
<dd>select the first three columns in 'file' and in each row multiply the first two entries and. subtract the third.</dd> 
<dt>gbget 'file()&lt;@x1+x2&gt;'</dt> 
<dd>print the sum of two subsequent columns</dd> 
<dt>gbget 'file(1:3){x2-2}'</dt> 
<dd>select the first three columns in 'file' for the rows whose second field is not lower then 2</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
