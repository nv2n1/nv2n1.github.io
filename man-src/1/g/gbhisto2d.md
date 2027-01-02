---
title: "gbhisto2d(1)"
name: "gbhisto2d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbhisto2d/"
description: "gbhisto2d – Produce 2D histogram from data"
---

<p>gbhisto2d – Produce 2D histogram from data</p> <h2>SYNOPSIS</h2>
<pre><code>gbhisto2d [options]</code></pre><h2>DESCRIPTION</h2>
<p>2D histogram on a regular grid. Data are read from standard input as couples (X,Y). If data are treated as continuous, equispaced bins are built and their center coordinates together with the required statistics are printed. For discrete variables, bins are built directly from the given variables. Transition matrices (option <b>-M</b> 5 and <b>-M</b> 8) have final states across the rows. In case of continuous variables it is also possible to consider rectangular matrices.</p> <h3>Options :</h3>
<dl> 
<dt><b>-M</b></dt> 
<dd>choose the statistics to print for each bin (default 0)</dd> 
<dt>0</dt> 
<dd>occurrences number for continuous binned variables (*)</dd> 
<dt>1</dt> 
<dd>relative frequency for continuous binned variables (*)</dd> 
<dt>2</dt> 
<dd>empirical density for continuous binned variables (*)</dd> 
<dt>3</dt> 
<dd>occurrences number for discrete symmetric variables (bins{X}=bins{Y})</dd> 
<dt>4</dt> 
<dd>relative frequency for discrete symmetric variables (bins{X}=bins{Y})</dd> 
<dt>5</dt> 
<dd>transition matrix (X=&gt;Y) for discrete symmetric variables (bins{X}=bins{Y})</dd> 
<dt>6</dt> 
<dd>occurrences number for discrete asymmetric variables</dd> 
<dt>7</dt> 
<dd>relative frequency for discrete asymmetric variables</dd> 
<dt>8</dt> 
<dd>transition matrix (X=&gt;Y) for continuous binned variables (*)</dd> 
<dt><b>-n</b></dt> 
<dd>number of equispaced bins where the histogram is computed. For output marked with (*), use comma ',' to specify different values for x and y coordinates. (default 10)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbhisto2d -n 20 &lt; file</dt> 
<dd>compute a 2D histrogram using 20x20 bins.</dd> 
<dt>gbhisto2d -M 8 -n 4 &lt; file</dt> 
<dd>compute transition matrix on equispaced bins for continuous variables.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
