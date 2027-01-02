---
title: "gbxcorr(1)"
name: "gbxcorr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbxcorr/"
description: "gbxcorr – Compute cross correlation matrix"
---

<p>gbxcorr – Compute cross correlation matrix</p> <h2>SYNOPSIS</h2>
<pre><code>gbxcorr [options]</code></pre><h2>DESCRIPTION</h2>
<p>Take as input a data matrix A with N rows and T columns</p>
<dl> 
<dt>A = [ a_{t,i} ]</dt> 
<dd>with t=1,..,T i=1,...,N</dd>
</dl>
<p>and compute the NxN correlation matrix C [ c_{i,j} ] following the method specified by option '-M': with method 0 it is</p>
<dl> 
 
<dd>c_{i,j} = 1/(T-1) \sum_t (a_{t,i}-m_i) (a_{t,j}-m_j)</dd>
</dl>
<p>where m_i is the i-th mean and with method 1 it is</p>
<dl> 
 
<dd>c_{i,j} = 1/T \sum_t a_{t,i} a_{t,j} .</dd>
</dl>
<p>Covariance is stored in the lower triangle while correlation coefficients are stored in the upper triangle.</p>
<p>WARNING: previous implementations were row-wise instead of column-wise</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b></dt> 
<dd>choose the method (default 0)</dd> 
<dt>0</dt> 
<dd>covariance/correlation with mean removal</dd> 
<dt>1</dt> 
<dd>covariance/correlation without mean removal</dd>
</dl>
<p><b>-F</b> specify the input fields separators (default &quot; \t&quot;)</p>
<p><b>-h</b> this help</p> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
