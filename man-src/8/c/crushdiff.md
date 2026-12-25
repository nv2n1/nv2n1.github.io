---
title: "crushdiff(8)"
name: "crushdiff"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crushdiff/"
description: "crushdiff – ceph crush map test tool"
---

<p>crushdiff – ceph crush map test tool</p> <h2>SYNOPSIS</h2>
<pre><code>crushdiff [ --osdmap osdmap ] [ --pg-dump pg-dump ]
[ --compiled ] [ --verbose ] command crushmap</code></pre><h2>DESCRIPTION</h2>
<p><b>crushdiff</b> is a utility that lets you test the effect of a crushmap change: number of pgs, objects, bytes moved. This is a wrapper around osdmaptool &lt;&gt;(8), relying on its <b>--test-map-pgs-dump</b> option to get the list of changed pgs. Additionally it uses pg stats to calculate the numbers of objects and bytes moved.</p>
<p>By default, <b>crushdiff</b> will use the cluster current osdmap and pg stats, which requires access to the cluster. Though one can use the <b>--osdmap</b> and <b>--pg-dump</b> options to test against previously obtained data.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--compiled</b></dt> 
<dd>The input/output crushmap is compiled. If the options is not specified the expected/returned crushmap is in txt (decompiled) format.</dd>
</dl><dl> 
<dt><b>--pg-dump &lt;pg-dump&gt;</b></dt> 
<dd>JSON output of <b>ceph pg dump</b>. If not specified <b>crushdiff</b> will try to get data running the command itself.</dd>
</dl><dl> 
<dt><b>--osdmap &lt;osdmap&gt;</b></dt> 
<dd>The cluster osdmap, obtained with <b>ceph osd getmap</b> command. If not specified <b>crushdiff</b> will try to get data running the command itself.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Produce diagnostic output.</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>compare</b> <i>crushmap</i></dt> 
<dd>Compare the crushmap from <i>crushmap</i> file with the crushmap from the cluster osdmap. The output will show the expected number of pgs, objects, bytes moved when the new crushmap is installed.</dd> 
<dt><b>export</b> <i>crushmap</i></dt> 
<dd>Export crushmap to <i>crushmap</i> file from the cluster osdmap.</dd> 
<dt><b>import</b> <i>crushmap</i></dt> 
<dd>Import crushmap from <i>crushmap</i> file to the cluster osdmap.</dd>
</dl><h2>EXAMPLE</h2>
<p>Get the current crushmap:</p> 
<pre>crushdiff export cm.txt
</pre>
<p>Edit the map:</p> 
<pre>$EDITOR cm.txt
</pre>
<p>Check the result:</p> 
<pre>crushdiff compare cm.txt
79/416 (18.99%) pgs affected
281/1392 (20.19%) objects affected
80/1248 (6.41%) pg shards to move
281/4176 (6.73%) pg object shards to move
730.52Mi/10.55Gi (6.76%) bytes to move
</pre>
<p>When running with <b>--verbose</b> option the output will also contain detailed information about the affected pgs, like below:</p> 
<pre>4.3     [0, 2, 1] -&gt; [1, 4, 2]
4.b     [0, 1, 3] -&gt; [2, 1, 3]
4.c     [4, 0, 1] -&gt; [4, 1, 2]
</pre>
<p>i.e. a pg number, and its old and the new osd active sets.</p>
<p>If the result is satisfactory install the updated map:</p> 
<pre>crushdiff import cm.txt
</pre>
<h2>AVAILABILITY</h2>
<p><b>crushdiff</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8), crushtool &lt;&gt;(8), osdmaptool &lt;&gt;(8),</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
