---
title: "gbkreg2d(1)"
name: "gbkreg2d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbkreg2d/"
description: "gbkreg2d – Kernel non linear regression for bivariate data"
---

<p>gbkreg2d – Kernel non linear regression for bivariate data</p> <h2>SYNOPSIS</h2>
<pre><code>gbkreg2d [options]</code></pre><h2>DESCRIPTION</h2>
<p>2D kernel estimation of conditional moments. Data are read from standard input as triplet (x,y,z). The moments of z are computed on a regular grid in x and y The kernel bandwidth if not provided with the option <b>-H</b> is set automatically. Different bandwidths can be specified for x and y. Different moments are given in different data block. Options <b>-n</b>, <b>-f</b>, <b>-H</b> and <b>-S</b> accept comma separated values to specify different values for x and y components</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of points where the estimation is computed (default 10)</dd> 
<dt><b>-f</b></dt> 
<dd>fraction of the support for which to print the result (default .9)</dd> 
<dt><b>-H</b></dt> 
<dd>set the kernel bandwidth explicitly</dd> 
<dt><b>-S</b></dt> 
<dd>scale the kernel bandwidth with respect to heuristic 'optimal'</dd> 
<dt><b>-K</b></dt> 
<dd>choose the kernel: 0 Epanenchnikov, 1 Rectangular, 2 Silverman type I 3 Silverman type II (default 0)</dd> 
<dt><b>-O</b></dt> 
<dd>set the output, comma separated list of m mean, v standard deviation, s skewness and k kurtosis (default m)</dd> 
<dt><b>-D</b></dt> 
<dd>switch off data de-variation procedure</dd> 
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
