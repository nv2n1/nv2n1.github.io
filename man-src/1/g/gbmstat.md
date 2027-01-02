---
title: "gbmstat(1)"
name: "gbmstat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbmstat/"
description: "gbmstat – Computing statistics in a moving windows"
---

<p>gbmstat – Computing statistics in a moving windows</p> <h2>SYNOPSIS</h2>
<pre><code>gbmstat [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute moving average. Data are read from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>number of steps to average (default 10)</dd> 
<dt><b>-t</b></dt> 
<dd>compute average for each column of input</dd> 
<dt><b>-D</b></dt> 
<dd>ignore NAN entries in computation</dd> 
<dt><b>-O</b></dt> 
<dd>set the output, comma separated list of mean, adev, std, var, skew, kurt, min ,max and nonan (default mean). nonan works only with option <b>-D</b></dd> 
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
