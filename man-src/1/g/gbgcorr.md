---
title: "gbgcorr(1)"
name: "gbgcorr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbgcorr/"
description: "gbgcorr – Gaussian kernel correlation dimension"
---

<p>gbgcorr – Gaussian kernel correlation dimension</p> <h2>SYNOPSIS</h2>
<pre><code>gbgcorr [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute the correlation dimension with a Gaussian kernel. One block of output is printed for each embedding dimension, the first column report the bandwidth, the second the associated correlation coefficient. Bandwidths are equispaced in a log scale from 1 (maximum) to 2^(<b>-n</b>+1) (minimum). n can be set on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>this help</dd> 
<dt><b>-l</b></dt> 
<dd>time lag (default 1)</dd> 
<dt><b>-m</b></dt> 
<dd>maximum embedding dimension (default 2)</dd> 
<dt><b>-t</b></dt> 
<dd>Theiler correction (default 1)</dd> 
<dt><b>-R</b></dt> 
<dd>seed (default 0)</dd> 
<dt><b>-p</b></dt> 
<dd>number of reference points (default 1)</dd> 
<dt><b>-r</b></dt> 
<dd>number of bandwidths (default 24)</dd> 
<dt><b>-s</b></dt> 
<dd>print standard errors</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
