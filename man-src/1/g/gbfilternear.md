---
title: "gbfilternear(1)"
name: "gbfilternear"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbfilternear/"
description: "gbfilternear – Filter too near data point in Euclidean metric"
---

<p>gbfilternear – Filter too near data point in Euclidean metric</p> <h2>SYNOPSIS</h2>
<pre><code>gbfilternear [options]</code></pre><h2>DESCRIPTION</h2>
<p>Filter out too near points. Each row represents Cartesian coordinates of a point in an Euclidean space, whose dimension is set by the number of columns. Rows are removed which are nearer than a minimal distance set with the option '-d'. The order is relevant as first entries are the last to be removed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>minimal allowed distance (default 1)</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
