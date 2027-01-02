---
title: "gbker2d(1)"
name: "gbker2d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbker2d/"
description: "gbker2d – Kernel density estimate for bivariate data"
---

<p>gbker2d – Kernel density estimate for bivariate data</p> <h2>SYNOPSIS</h2>
<pre><code>gbker2d [options]</code></pre><h2>DESCRIPTION</h2>
<p>2D kernel density estimation on an equispaced grid. Data are read from standard input as couple (x,y). The kernel bandwidth if not provided with the option <b>-H</b> is set automatically. Different bandwidths can be specified for x and y.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of points where the density is computed (default 10) use comma (,) to specify different values for x and y components</dd> 
<dt><b>-H</b></dt> 
<dd>set the kernel bandwidth explicitly; use comma (,) to specify different values for x and y components</dd> 
<dt><b>-S</b></dt> 
<dd>scale the kernel bandwidth with respect to euristic 'optimal' value; use comma (,) to specify different values for x and y components</dd> 
<dt><b>-K</b></dt> 
<dd>choose the kernel to use: 0: Epanenchnikov 1: Rectangular 2: Silverman type 1 3: Silverman type 2 (default 0)</dd> 
<dt><b>-D</b></dt> 
<dd>switch off data de-variation procedure</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbker2d -n 10,20 -K 1 &lt; file</dt> 
<dd>compute the kernel on an equispaced grid 10x20 using a rectangular kernel</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
