---
title: "gbstat(1)"
name: "gbstat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbstat/"
description: "gbstat – Basic descriptive statistics of data"
---

<p>gbstat – Basic descriptive statistics of data</p> <h2>SYNOPSIS</h2>
<pre><code>gbstat [options]</code></pre><h2>DESCRIPTION</h2>
<p>Sample statistics. Compute mean, standard deviation, skewness, kurtosis, average deviation, minimum, maximum, median (if option <b>-m</b> is specified) and number of valid observations. Option <b>-O</b> allows one to select specific statistics. With option <b>-t</b> statistics are printed for each column of data separately. A header line is added with the meaning of the different columns. The mode is computed using the Half-Sample method.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b></dt> 
<dd>add the sample median to the estimated statistics</dd> 
<dt><b>-t</b></dt> 
<dd>print statistics for each column of input</dd> 
<dt><b>-s</b></dt> 
<dd>short: mean std skew kurt adev min max (median) num</dd> 
<dt><b>-O</b></dt> 
<dd>select output: mean,std,var, skew,kurt,adev,min,max,median,num,mode</dd> 
<dt><b>-o</b></dt> 
<dd>set the output format (default '%12.6e')</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd>
</dl>
<p><b>-h</b> this help</p> <h2>EXAMPLES</h2>
<dl> 
<dt>gbstat -O median,kurt &lt; file</dt> 
<dd>compute the median and the kurtosis of all the data in 'file'</dd> 
<dt>gbstat -ts &lt; file</dt> 
<dd>compute statistics for each columns separately. Since option -s is provided, the header is omitted.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
