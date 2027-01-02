---
title: "ann_sample(1)"
name: "ann_sample"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ann_sample/"
description: "ann_sample – Sample program for the ANN library"
---

<p>ann_sample – Sample program for the ANN library</p> <h2>SYNOPSIS</h2>
<pre><code>  ann_sample [-d dim] [-max m] [-nn k] [-e eps] [-df data] [-qf query]</code></pre><h2>DESCRIPTION</h2>
<p>This is a sample program for the the Approximate Nearest Neighbor Searching library. Results are sent to the standard output. To run a demo, try:</p>

<pre>    ann_sample -df /usr/share/doc/ann-tools/data.pts -qf /usr/share/doc/ann-tools/query.pts
</pre>
<p>and compare the result with</p>

<pre>    /usr/share/doc/ann-tools/sample.save
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>-d dim</dt> 
<dd>dimension of the space (default = 2)</dd> 
<dt>-max m</dt> 
<dd>maximum number of data points (default = 1000)</dd> 
<dt>-nn k</dt> 
<dd>number of nearest neighbors per query (default 1)</dd> 
<dt>-e eps</dt> 
<dd>the error bound (default = 0.0)</dd> 
<dt>-df data</dt> 
<dd>name of file containing data points</dd> 
<dt>-qf query</dt> 
<dd>name of file containing query points</dd>
</dl> <h2>AUTHOR</h2>
<p>Sunil Arya and David Mount</p> <h2>COPYRIGHT</h2>
<p>This man page is Copyright (C) 2007 Rafael Laboissiere &lt;rafael AT debian DOT org&gt; and released under the GNU GPL, version 3 or later. It was written for the Debian distribution but may be used by others.</p> <h2>SEE ALSO</h2>
<p>ann2fig (1)</p>
