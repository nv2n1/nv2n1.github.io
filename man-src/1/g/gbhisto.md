---
title: "gbhisto(1)"
name: "gbhisto"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbhisto/"
description: "gbhisto – Produce histogram from data"
---

<p>gbhisto – Produce histogram from data</p> <h2>SYNOPSIS</h2>
<pre><code>gbhisto [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute histogram counting the occurrences of each value (discrete data) or binning the values on a regular grid (continuous data). Data are read from standard input. For discrete data, values and their occurrences are printed; For binned data, the bin reference point and the relative statistics are printed. The type of variable and the statistics can be set with option <b>-M</b>. The binning grid can be linear, logarithmic or geometric. The bin reference point is the algebraic midpoint for linear binning and the geometric midpoint for log or geometric binning. The reference point can be moved using option <b>-S</b>. Set it to 0 for the lower bound or to 1 for the upper bound.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of equispaced bins where the histogram is computed (default 10)</dd> 
<dt><b>-w</b></dt> 
<dd>min,max set manually the binning window</dd> 
<dt><b>-M</b></dt> 
<dd>set the type of output (default 0)</dd> 
<dt>0</dt> 
<dd>occurrences number (continuous binned variable)</dd> 
<dt>1</dt> 
<dd>relative frequency (continuous binned variable)</dd> 
<dt>2</dt> 
<dd>empirical density (continuous binned variable)</dd> 
<dt>3</dt> 
<dd>occurrences number (discrete variable)</dd> 
<dt>4</dt> 
<dd>relative frequency (discrete variable)</dd> 
<dt>5</dt> 
<dd>CDF (left cumulated probability; continuous binned variable)</dd> 
<dt>6</dt> 
<dd>inverse CDF (1-CDF; continuous binned variable)</dd> 
<dt><b>-B</b></dt> 
<dd>set the type of binning (default 0)</dd> 
<dt>0</dt> 
<dd>linear</dd> 
<dt>1</dt> 
<dd>logarithmic</dd> 
<dt>2</dt> 
<dd>geometric</dd> 
<dt><b>-S</b></dt> 
<dd>set the bin reference point (default 0.5)</dd> 
<dt><b>-r</b></dt> 
<dd>set the ratio for geometrical binning (default 1.618)</dd> 
<dt><b>-t</b></dt> 
<dd>print the histogram for each imput column</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
