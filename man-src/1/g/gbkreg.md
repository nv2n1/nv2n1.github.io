---
title: "gbkreg(1)"
name: "gbkreg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbkreg/"
description: "gbkreg – Kernel non linear regression function"
---

<p>gbkreg – Kernel non linear regression function</p> <h2>SYNOPSIS</h2>
<pre><code>gbkreg [options]</code></pre><h2>DESCRIPTION</h2>
<p>Kernel estimation of conditional moments. Data are read from standard input as couple (x,y). The moments of y are computed on a regular grid in x. The kernel bandwidth, if not provided with the option <b>-H</b>, is set automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of equispaced points where moments are computed (default 64)</dd> 
<dt><b>-H</b></dt> 
<dd>set the kernel bandwidth</dd> 
<dt><b>-S</b></dt> 
<dd>scale the automatic kernel bandwidth</dd> 
<dt><b>-K</b></dt> 
<dd>choose the kernel to use (default 0)</dd> 
<dt>0</dt> 
<dd>Epanenchnikov</dd> 
<dt>1</dt> 
<dd>Rectangular</dd> 
<dt>2</dt> 
<dd>Gaussian</dd> 
<dt><b>-M</b></dt> 
<dd>choose the method to compute the density (default 1)</dd> 
<dt>0</dt> 
<dd>FFT (number of points rounded to nearest power of 2)</dd> 
<dt>1</dt> 
<dd>discrete convolution (only with compact kernels)</dd> 
<dt>2</dt> 
<dd>explicit summation (can be long)</dd> 
<dt><b>-O</b></dt> 
<dd>set the output, comma separated list of m mean, v standard deviation, s skewness and k kurtosis (default m)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbkreg -M 2 &lt; file</dt> 
<dd>compute the kernel regression of the entries in the second column of 'file' vs. the entries in the first column. If more data columns exist in file they are ignored. Explicit summation method (slower) is used.</dd> 
<dt>gbkreg -02 &lt; file</dt> 
<dd>compute the kernel regression of the standard deviation of the entries in the second column of 'file' vs. the entries in the first colum</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
