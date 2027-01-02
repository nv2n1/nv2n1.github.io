---
title: "gbdummyfy(1)"
name: "gbdummyfy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbdummyfy/"
description: "gbdummyfy – Produce dummies from labels"
---

<p>gbdummyfy – Produce dummies from labels</p> <h2>SYNOPSIS</h2>
<pre><code>gbdummyfy [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command reads from standard input a text file with space separated columns. The entry in one column (the first by default) are considered labels and expanded into a matrix of dummies , i.e. of 0 and 1 values. The number of columns of the matrix is equal to the number of different labels. Each row contains '1' in the place of the associated labels in the sorted list of labels, and '0' everywehere else. Since in general one less dummy variable is required than the number of labels, you can remove one column of dummies using the option '-d'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-c</b></dt> 
<dd>set the column of labels (default 1)</dd> 
<dt><b>-d</b></dt> 
<dd>which column to remove, counting from 1 (default none)</dd> 
<dt><b>-v</b></dt> 
<dd>print the labels and associated positions to standard error</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>echo &quot;a 1\nb 2&quot; | gbdummyfy</dt> 
<dd>create a 4x3 marix with dummy values relative to labels 'a' and 'b'</dd>
</dl>
<p>This program requires awk or gawk. Notice that it simply expands the data adding new columns. When using the resulting the resulting matrix in other utilities, the user should specify explicitly which dummies variable to use and how.</p>
<p>A simple linear dependency can be automatically generated for 'gblreg' by inserting the following expression in the functional specification</p>
<p>`seq 3 12 | sed 's/\(.*\)/\+d\1\*x\1/' | tr -d '\n'`</p>
<p>and</p>
<p>`seq 3 12 | sed 's/\(.*\)/,\1=0/' | tr -d '\n'`</p>
<p>among the initial conditions. In this case there are 10 different values for the dummy. They occupy column positions from 3 to 12 and their initial value is zero.</p> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2015 Giulio Bottazzi</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
