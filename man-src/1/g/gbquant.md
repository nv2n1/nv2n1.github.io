---
title: "gbquant(1)"
name: "gbquant"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbquant/"
description: "gbquant – Print quantiles of data distribution"
---

<p>gbquant – Print quantiles of data distribution</p> <h2>SYNOPSIS</h2>
<pre><code>gbquant [options]</code></pre><h2>DESCRIPTION</h2>
<p>Print distribution quantiles. Data are read from standard input. If no <b>-x</b> or <b>-q</b> options are provided, a quantiles table is plotted. The number of quantiles can be chosen with <b>-n</b>. The option <b>-x</b> #1 prints the quantile associated with the value #1, while <b>-q</b> #2 print the value associate with the quantile #2. Of course #2 must be between 0 and 1. Multiple values can be provided to <b>-x</b> or <b>-q</b>, separated with commas. With <b>-w</b> #1,#2 all the observations inside the quantile range [#1,#2) are printed. If more columns are provided with option <b>-t</b>, the specified action is repeated on each column. Without <b>-t</b>, columns are pooled unless <b>-w</b> is specified, in which case all rows whose first element is inside the range are printed. A different column for sorting can be specified with option <b>-W</b>. If 0 is specified, the cut is applied with respect to all columns. With option <b>-Q</b> each entry is replaced with the quantile range it belongs to, with respect to the distribution obtained from the entries in its column.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of quantiles to print (default 10)</dd> 
<dt><b>-x</b></dt> 
<dd>print the quantile (interpolated) associated with the value</dd> 
<dt><b>-q</b></dt> 
<dd>print the value (interpolated) associated with the quantile</dd> 
<dt><b>-e</b></dt> 
<dd>print the (asymptotic) error for <b>-x</b> or <b>-q</b>; doesn't work with <b>-t</b></dd> 
<dt><b>-Q</b></dt> 
<dd>replace each element with the quantile range it belongs to</dd> 
<dt><b>-w</b></dt> 
<dd>print observations inside a quantile windows</dd> 
<dt><b>-W</b></dt> 
<dd>set the column to use (default 1)</dd> 
<dt><b>-t</b></dt> 
<dd>consider separately each column of input</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbquant -W 0 -w 0.1,0.9 &lt; file</dt> 
<dd>print the rows whose fields are all in the center deciles.</dd> 
<dt>gbquant -q 0.5 &lt; file</dt> 
<dd>print the median of the observations in 'file'.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
