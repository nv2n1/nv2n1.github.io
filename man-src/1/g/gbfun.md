---
title: "gbfun(1)"
name: "gbfun"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbfun/"
description: "gbfun – Apply functions to table of data"
---

<p>gbfun – Apply functions to table of data</p> <h2>SYNOPSIS</h2>
<pre><code>gbfun [options] &lt;function definition&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Compute specified functions on data read from standard input. The default is to perform the computation column-wise, on each row of data separately. Variable 'xi' stands for the i-th column while 'x0' stands for the row number, e.g. a function f(x1,x2) operates on the first and secod column. With the option <b>-t</b> the function is computed, in turn, on every column. In this case f(x1,x2) stands for a function of the column itself and of the following column (the index being a lead operator). In these cases 'x' is equivalent to 'x1'. With <b>-r</b> or <b>-R</b> the function is recursevely computed &quot;columwise&quot; on each row. In this case the variable 'x' identifies the result of the previous evaluation. A lag operator can be specified with the letter l, like in 'x1l2', which means the first column two steps before. More functions can be specified and will be considered in turn.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-T</b></dt> 
<dd>compute the function row-wise, on each column separately.</dd> 
<dt><b>-t</b></dt> 
<dd>compute on each column</dd> 
<dt><b>-r</b></dt> 
<dd>set initial value and compute recursively</dd> 
<dt><b>-R</b></dt> 
<dd>set initial value, compute recursively and print intermediary results</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-o</b></dt> 
<dd>set the output format (default '%12.6e')</dd> 
<dt><b>-s</b></dt> 
<dd>set the output separation string (default ' ')</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbfun 'x0+log(x2)' &lt; file</dt> 
<dd>print the log of the second column of 'file' adding the progressive number of the row</dd> 
<dt>gbfun -T 'x0+log(x2)' &lt; file</dt> 
<dd>print the log of the second row of 'file' adding the progressive number of the column</dd> 
<dt>gbfun -r 0 'x+sqrt(x1)' &lt; file</dt> 
<dd>print the sum of the square root of the elements of the first column of 'file'</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
