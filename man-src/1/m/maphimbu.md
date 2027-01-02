---
title: "maphimbu(1)"
name: "maphimbu"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maphimbu/"
description: "maphimbu – histogram builder for 1-d numerical and text data"
---

<p>maphimbu – histogram builder for 1-d numerical and text data</p> <h2>SYNOPSIS</h2>
<pre><code>maphimbu [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>This program produces 1-d histograms from numerical or text data input. It can be also used to estimate the probability distribution function of a numerical variable - see http://en.wikipedia.org/wiki/Probability_density_function.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b> &lt;int&gt;</dt> 
<dd>x-data column (default is 1)</dd> 
<dt><b>-y</b> &lt;int&gt;</dt> 
<dd>y-data column (default is 2); It is considered only when combined with '-m' or '-S'</dd> 
<dt><b>-d</b> &lt;float|int&gt;</dt> 
<dd>delta size (dx-resolution) in case of numerical data; Keep in mind that 2 is not the same as 2.0: in the first case the numbers are treated as integers, in the latter as floats.</dd> 
<dt><b>-n</b></dt> 
<dd>normalize the result A) non-numerical data: n(x) = counts(x)/sum_of_counts B) numerical data: the normalized probability density func.</dd> 
<dt>is P(-INF &lt; x &lt;INF) = Int_[-INF:INF] P(x)*dx = 1 ;</dt> 
<dd>For the numerical integration an open x-data interval is assumed.</dd> 
<dt><b>-N</b></dt> 
<dd>normalize data against the total sum of counts (same as option '-n' with case A forced)</dd> 
<dt><b>-U</b></dt> 
<dd>normalize the result with x-range mapped to unit; The x-values are mapped to the interval [0:1], respectively Int_[0:1] P(x)*dx = 1; This option is mutually exclusive with '-n'.</dd> 
<dt><b>-S</b></dt> 
<dd>compute sums and normalized sums of y-values; The total sum of all y-values is used for the normalization.</dd> 
<dt><b>-m</b></dt> 
<dd>compute the arithmetic average of the y-values in the underlying x-bin</dd> 
<dt><b>-a</b></dt> 
<dd>compute accumulated sums of the result data column (default is colum 2, or 3 in case of normalization); The program 'mintegrate' is need in this case.</dd> 
<dt><b>-s</b> &lt;int&gt;</dt> 
<dd>sort output using the specified column; Header is skipped in this case.</dd> 
<dt><b>-g</b> &lt;int&gt;</dt> 
<dd>sort output numerically using the specified column; Header is skipped in this case.</dd> 
<dt><b>-r</b></dt> 
<dd>do reverse sorting (in combination with '-g' and '-s')</dd> 
<dt><b>-C</b></dt> 
<dd>center histogram bins (shifts x-axis by 0.5*dx)</dd> 
<dt><b>-X</b></dt> 
<dd>treat hole line as one string (single data record)</dd> 
<dt><b>-H</b></dt> 
<dd>print a data description header</dd> 
<dt><b>-V</b></dt> 
<dd>print program version and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version and copyright information</dd> 
<dt><b>--help</b></dt> 
<dd>display help</dd> 
<dt><b>-h</b></dt> 
<dd>display short help (options summary)</dd>
</dl>
<p>Note: this program is not intended for use in high order numerical computations.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gnu@mirendom.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2007, 2009, 2011-2013 Dimitar Ivanov</p>
<p>License: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
