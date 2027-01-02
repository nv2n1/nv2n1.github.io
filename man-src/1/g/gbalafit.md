---
title: "gbalafit(1)"
name: "gbalafit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbalafit/"
description: "gbalafit – Fit an asymmetric Laplace density"
---

<p>gbalafit – Fit an asymmetric Laplace density</p> <h2>SYNOPSIS</h2>
<pre><code>gbalafit [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>Fit asymmetric Laplace density. Read data from files or from standard input With output option '4' prints the log-likelihood as a function of m</p>
<p>input.</p>
<dl> 
 
<dd>Options: <b>-O</b> output type (default 0)</dd>
</dl>
<dl> 
<dt>0</dt> 
<dd>parameters m al ar and negative log-likelihood</dd> 
<dt>1</dt> 
<dd>the estimated distribution function computed on the provided points</dd> 
<dt>2</dt> 
<dd>the estimated density function computed on the provided points</dd> 
<dt>3</dt> 
<dd>parameters m,al,ar their standard errors and correlations</dd> 
<dt>4</dt> 
<dd>log-likelihood profile</dd> 
<dt><b>-m</b></dt> 
<dd>the mode is not estimated but is set to the value provided</dd> 
<dt><b>-x</b></dt> 
<dd>initial value of m or plot range if output type is '4' (default 0)</dd> 
<dt><b>-n</b></dt> 
<dd>number of plotted points if output type is '4' (default 10)</dd> 
<dt><b>-V</b></dt> 
<dd>verbosity level (default 0)</dd> 
<dt>0</dt> 
<dd>just the final result</dd> 
<dt>1</dt> 
<dd>headings and summary table</dd> 
<dt>2</dt> 
<dd>intermediate steps results</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbalafit -m 1 &lt;file</dt> 
<dd>estimate al and ar with m=1</dd> 
<dt>gbalafit -O 4 -x -1,1 &lt;file</dt> 
<dd>print the log-likelihood on a regular grid from -1 to 1. The grid has 10 points.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
