---
title: "pgraph(1)"
name: "pgraph"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgraph/"
description: "pgraph – compile graphs into pic input"
---

<p>pgraph – compile graphs into pic input</p> <h2>SYNOPSIS</h2>
<pre><code>pgraph [ options ] [ filename ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pgraph</b> is a perl script which takes sets of X Y data and generates a (human readable) pic program that will produce the graphed data. The output is designed such that you can save it in a file and tweak it to make it fit your document. Try one and look at the output. The output is actually commented.</p>
<p>The graph is autosized and auto ticked.</p>
<p>The input data format is similar that of xgraph(1), i.e.,</p>

<pre>&quot;sloped across
1 1
2 2
3 3
&quot;straight across
1 4
2 4
3 4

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
<dd>make the graph take the whole page, and be about 8 inches tall by 7 inches wide and the title is +8 points.</dd> 
<dt>-slide</dt> 
<dd>make the graph be 4.25 inches square to fit in slides, in a helvetica bold 10 point font.</dd> 
<dt>-small</dt> 
<dd>make the graph be small, 1.75 inches square, and use an 8 point bold font.</dd> 
<dt>-grapheach</dt> 
<dd>draw each data set in its own graph.</dd> 
<dt>-nolabels</dt> 
<dd>no X/Y/Title labels.</dd> 
<dt>-notitle</dt> 
<dd>no Title label.</dd> 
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
<dd>convert X input into log base 2 of X input.</dd> 
<dt>-logy</dt> 
<dd>convert Y input into log base 2 of Y input.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Workstation price performance from a Digital ad. Process with</p>

<pre>graph -rev workstations | groff -TX75
%T Workstation Price / Performance, 6/93
%X SPECINT 92 Performance
%Y Price in $1000's
&quot;Dec AXP line
35 5
65 10
78 15
110 70
&quot;Sun SPARC line
25 4
25 8
38 16
48 21
52 23
64 27

</pre><h2>QUARTILE FORMAT</h2>
<p>Data points are <b>x y1 y2 y3 y4 y5</b>. You get a two lines from the first two y values, a mark at the third, and another line from the last two.</p> <h2>SEE ALSO</h2>
<p><b>gtroff</b>(1), <b><a href="/docs/linux/man/1-gpic/">gpic</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>BUGS</h2>
<p>-grapheach assumes the set of N graphs will fit on one page.</p>
<p>Since it is just a simple perl script, I tend to be constantly adding one more feature on the fly. Consult the script for the latest set of options. Development is typically done by using the closest set of options to generate the graph, massage the graph to do what you want, then add that set of changes as a new option.</p>
<p>This isn't done as much as I would like. It isn't integrated with the groff preprocessor yet. It doesn't know about .GS/.GE things. I use it to manually generate a pic file and then include that.</p>
<p>I need to include some example data sets with pgraph.</p>
