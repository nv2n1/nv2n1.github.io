---
title: "gbgrid(1)"
name: "gbgrid"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbgrid/"
description: "gbgrid – Produce grid of data"
---

<p>gbgrid – Produce grid of data</p> <h2>SYNOPSIS</h2>
<pre><code>gbgrid [options] &lt;function definition&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Generate a grid using function f(r,c) where r is the row index and c is the column index. Indeces start from 1. If more than one function are provided they are printed one after the other.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>specify number of rows (default 10)</dd> 
<dt><b>-r</b></dt> 
<dd>specify number of columns (default 10)</dd> 
<dt><b>-o</b></dt> 
<dd>set the output format (default '%12.6e')</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbgrid -c 1 -r 10 r+c</dt> 
<dd>generates a vector with elements equal to the sum of the row and column indexes</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
