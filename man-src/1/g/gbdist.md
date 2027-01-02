---
title: "gbdist(1)"
name: "gbdist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbdist/"
description: "gbdist – Produce cumulative distribution from data"
---

<p>gbdist – Produce cumulative distribution from data</p> <h2>SYNOPSIS</h2>
<pre><code>gbdist [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute the empirical probability distribution function as F(x_k) = k/N where x_k is the k-th ordered observation, that is k-1 observations are smaller then x_k and n-k are larger, and N is the sample size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>print right cumulated distribution function, i.e. 1-F(x)</dd> 
<dt><b>-i</b></dt> 
<dd>print multiple points for identical observations</dd> 
<dt><b>-t</b></dt> 
<dd>print the distribution for each column of input</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
