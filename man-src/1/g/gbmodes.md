---
title: "gbmodes(1)"
name: "gbmodes"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbmodes/"
description: "gbmodes – Analyze multimodality in univariate data"
---

<p>gbmodes – Analyze multimodality in univariate data</p> <h2>SYNOPSIS</h2>
<pre><code>gbmodes [options]</code></pre><h2>DESCRIPTION</h2>
<p>Multimodality analysis via kernel density estimation. Compute the maximal kernel bandwidth h_c(M) for which #(modes in the estimated density)&gt;M.The significance of h_c is computed via smoothed bootstrap. Read data from std. input. Print the couple h_c p(h_c) and the modal values (set with <b>-O</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of equispaced points where the density is computed (default 100)</dd> 
<dt><b>-m</b></dt> 
<dd>number of modes (default 1)</dd> 
<dt><b>-r</b></dt> 
<dd>search range for modes; comma separated couple 'data_min,data_max'</dd> 
<dt><b>-s</b></dt> 
<dd>scale the search range to [min*s+(1-s)*Max,Max*s+(1-s)*min] (default 1)</dd> 
<dt><b>-e</b></dt> 
<dd>relative tolerance on h_c value (default 1e-6)</dd> 
<dt><b>-S</b></dt> 
<dd>significance level (for Hall-York correction) (default .05)</dd> 
<dt><b>-t</b></dt> 
<dd>number of bootstrap trials used for significance computation (default 1000)</dd> 
<dt><b>-R</b></dt> 
<dd>RNG seed for bootstrap trials (default 0)</dd> 
<dt><b>-K</b></dt> 
<dd>choose the kernel to use: 0 Gaussian or 1 Laplacian (default 0)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode (more verbose if provided 2 times)</dd> 
<dt><b>-O</b></dt> 
<dd>output type (default 0)</dd> 
<dt>0</dt> 
<dd>h_c p(h_c) [modes locations]</dd> 
<dt>1</dt> 
<dd>h_c [modes locations and heights]</dd> 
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
