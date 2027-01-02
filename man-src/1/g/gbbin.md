---
title: "gbbin(1)"
name: "gbbin"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbbin/"
description: "gbbin – A program to bin data"
---

<p>gbbin – A program to bin data</p> <h2>SYNOPSIS</h2>
<pre><code>gbbin [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute binned statistics. Data are read from standard input as records (X,Y1,Y2,...). Equipopulated bins are built with respect to the first field X. Option <b>-O</b> decide which statistics are printed for each bin. With options <b>-x</b>, <b>-y</b> or <b>-c</b> elements in different bins are split in different columns.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>set the number of equipopulated bins (default 10)</dd> 
<dt><b>-w</b></dt> 
<dd>min,max set manually the binning window. Ignored with <b>-x</b>,-y and <b>-c</b></dd> 
<dt><b>-O</b></dt> 
<dd>set the output with a comma separated list of variables: xmean, xmin, xmax, xstd, xmedian, ymean, yadev, ystd, yvar, yskew, ykurt, ymin, ymax, ymedian, num (default xmean, ymean)</dd> 
<dt><b>-c</b>#</dt> 
<dd>the values in column # are split in different columns; # can be a comma separated list of columns</dd> 
<dt><b>-x</b></dt> 
<dd>equivalent to <b>-c</b> 1</dd> 
<dt><b>-y</b></dt> 
<dd>equivalent to <b>-c</b> 2</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbbin -n 20 &lt; file</dt> 
<dd>split the records (line) in 20 bins according to first field. Print the average value of the bin entries for each column. If 'file' has 3 columns, the output has twenty rows and three columns.</dd> 
<dt>gbbin -O ymedian &lt; file</dt> 
<dd>bin the records with respect to the first value and print the median value of the other columns in each bin</dd> 
<dt>gbbin -c 3 &lt; file</dt> 
<dd>the binned values of the third columns are printed on separate columns. The output has ten columns.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
