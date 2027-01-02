---
title: "gbnear(1)"
name: "gbnear"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbnear/"
description: "gbnear – Produce nearest neighborhood density estimate"
---

<p>gbnear – Produce nearest neighborhood density estimate</p> <h2>SYNOPSIS</h2>
<pre><code>gbnear [options]</code></pre><h2>DESCRIPTION</h2>
<p>Nearest neighbors density estimation. Data are read from standard input. The density is computed on a regular grid.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of points where the density is computed (default 10)</dd> 
<dt><b>-k</b></dt> 
<dd>number of neighbors points considered (default 2)</dd> 
<dt><b>-K</b></dt> 
<dd>choose the kernel to use: 0 Epanenchnikov, 1 Rectangular (default 0)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
