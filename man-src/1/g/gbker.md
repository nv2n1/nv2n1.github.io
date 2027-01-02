---
title: "gbker(1)"
name: "gbker"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbker/"
description: "gbker – Produce kernel density estimation"
---

<p>gbker – Produce kernel density estimation</p> <h2>SYNOPSIS</h2>
<pre><code>gbker [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute the kernel density estimation on an equispaced grid. Data are read from standard input. The kernel bandwidth, if not provided with the option <b>-H</b>, is set automatically using simple heuristics. Normally the whole support is displayed. The option <b>-w</b> can be used to restrict the computation to specific range of values. The method used to compute the density is set by the option <b>-M</b>. The boundaries of the grid are slightly different in the different cases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of equispaced points/bins where the density is computed (default 64)</dd> 
<dt><b>-w</b></dt> 
<dd>set the grid boundaries with min,max (default whole support)</dd> 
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
<dt>3</dt> 
<dd>Laplacian</dd> 
<dt><b>-M</b></dt> 
<dd>choose the method for density computation (default 0)</dd> 
<dt>0</dt> 
<dd>use FFT (# grid points rounded to nearest power of 2)</dd> 
<dt>1</dt> 
<dd>use discrete convolution (compact kernels only; bins&gt;2)</dd> 
<dt>2</dt> 
<dd>explicit summation (boundaries excluded)</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbker -n 128 -K 2 &lt; file</dt> 
<dd>use a Gaussian kernel to compute the density on 128 equispaced points with the FFT approach. All the data in 'file' are used, multiple columns are pooled.</dd> 
<dt>gbker -K 3 -M 2 &lt; file</dt> 
<dd>use a Laplacian kernel to compute the density on 64 points. The method used is the explicit summation.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
