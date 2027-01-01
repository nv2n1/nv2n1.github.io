---
title: "lmbench-graph(1)"
name: "lmbench-graph"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lmbench-graph/"
description: "graph – compile graphs into pic input"
---

<p>graph – compile graphs into pic input</p> <h2>SYNOPSIS</h2>
<pre><code>graph [ options ] [ filename ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>graph</b> is a perl script which takes sets of X Y data and generates a (human readable) pic program that will produce the graphed data. The output is designed such that you can save it in a file and tweak it to make it fit your document. Try one and look at the output. The output is actually commented.</p>
<p>The graph is autosized and auto ticked.</p>
<p>The input data format is similar that of xgraph(1), i.e.,</p>

<pre>1 1
2 2
3 3
&quot;sloped across
1 4
2 4
3 4
&quot;straight across

</pre><h2>CONTROL OPTIONS</h2>
<p>You may set the graph title, the X title, and the Y title with the following control sequences in the data stream:</p>

<pre>%T Graph title in +4 point font
%X X axis title and/or units in +2 point font
%Y Y axis title and/or units in +2 point font
%fakemax-X &lt;value&gt;     force graph to be that big
%fakemax-Y &lt;value&gt;     force graph to be that big
%fakemin-X &lt;value&gt;     force graph to be that small
%fakemin-Y &lt;value&gt;     force graph to be that small

</pre><h2>OPTIONS</h2>
<dl> 
<dt>-rev</dt> 
<dd>reverse X/Y data sense (and titles). Note this is done after processing any fudging of the input data stream(s) (see -xk, -yk, -logx, etc below).</dd> 
<dt>-below</dt> 
<dd>put data set titles below the graph rather than to the right.</dd> 
<dt>-close</dt> 
<dd>no extra space around the data's endpoints.</dd> 
<dt>-qline</dt> 
<dd>connect the quartile center points.</dd> 
<dt>-grid</dt> 
<dd>dotted line grid marks.</dd> 
<dt>-nobox</dt> 
<dd>no box around whole graph.</dd> 
<dt>-big</dt> 
<dd>make the graph take the whole page.</dd> 
<dt>-medium</dt> 
<dd>make the graph take about 1/2 the page.</dd> 
<dt>-small</dt> 
<dd>make the graph be small.</dd> 
<dt>-grapheach</dt> 
<dd>draw each data set in its own graph.</dd> 
<dt>-nolabels</dt> 
<dd>no X/Y/Title labels.</dd> 
<dt>-nodatal</dt> 
<dd>no data set labels.</dd> 
<dt>-nomarks</dt> 
<dd>do not mark each data point with distinct markers (endpoints are still marked).</dd> 
<dt>-k</dt> 
<dd>print values larger than 1000 as value/1000.</dd> 
<dt>-xk</dt> 
<dd>multiply X input by 1024 (blech).</dd> 
<dt>-yk</dt> 
<dd>multiply Y input by 1024 (blech).</dd> 
<dt>-xm</dt> 
<dd>multiply X input by 1024*1024 (blech).</dd> 
<dt>-ym</dt> 
<dd>multiply Y input by 1024*1024 (blech).</dd> 
<dt>-logx</dt> 
<dd>convert X input into lag base 2 of X input.</dd> 
<dt>-logy</dt> 
<dd>convert Y input into lag base 2 of Y input.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Workstation price performance from a Digital ad. Process with</p>

<pre>graph -rev workstations | groff -TX75
&quot;%T Workstation Price / Performance, 6/93
&quot;%X SPECINT 92 Performance
&quot;%Y Price in $1000's
35 5
65 10
78 15
110 70
&quot;Dec AXP line
25 4
25 8
38 16
48 21
52 23
64 27
&quot;Sun SPARC line

</pre><h2>QUARTILE FORMAT</h2>
<p>Data points are <b>x y1 y2 y3 y4 y5</b>. You get a two lines from the first two y values, a mark at the third, and another line from the last two.</p> <h2>SEE ALSO</h2>
<p><b>gtroff</b>(1), <b><a href="/docs/linux/man/1-gpic/">gpic</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>BUGS</h2>
<p>This should probably be called pic_graph or something like that.</p>
<p>This isn't done as much as I would like. It isn't integrated with the groff preprocessor yet. It doesn't know about .GS/.GE things. I use it to manually generate a pic file and then include that.</p>
