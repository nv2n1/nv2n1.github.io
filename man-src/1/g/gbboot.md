---
title: "gbboot(1)"
name: "gbboot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbboot/"
description: "gbboot – Bootstrap user provided data"
---

<p>gbboot – Bootstrap user provided data</p> <h2>SYNOPSIS</h2>
<pre><code>gbboot [options]</code></pre><h2>DESCRIPTION</h2>
<p>Data bootstrap. Random sampling with replacement or addition of noise. In the last case the option <b>-n</b> set the number of times the entire sample is printed with a random noise added. The noise is uniformly distributed around zero with semi-width equal to the minimal positive distance between consecutives observations times a fraction set with option</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>set the number of deviates (default =sample size)</dd> 
<dt><b>-O</b></dt> 
<dd>type of output (default 0):</dd> 
<dt>0</dt> 
<dd>flatten input in one distribution</dd> 
<dt>1</dt> 
<dd>multivariate output: rows with independent columns</dd> 
<dt>2</dt> 
<dd>multivariate output: rows with fixed columns</dd> 
<dt>3</dt> 
<dd>flatten and smoothed (EDF linear interpolation)</dd> 
<dt>4</dt> 
<dd>add noise to data</dd> 
<dt>5</dt> 
<dd>multivariate output: rows with fixed blocks</dd> 
<dt><b>-e</b></dt> 
<dd>noise term ( default .5)</dd> 
<dt><b>-R</b></dt> 
<dd>set the rng seed (default 0)</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
