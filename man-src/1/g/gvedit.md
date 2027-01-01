---
title: "gvedit(1)"
name: "gvedit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gvedit/"
description: "gvedit – simple graph editor and viewer"
---

<p>gvedit – simple graph editor and viewer</p> <h2>SYNOPSIS</h2>
<pre><code>gvedit [ -sv? ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gvedit</b> provides a simple graph editor and viewer. It allows many graphs to be viewed at the same time. The text of each graph is displayed in its own text window.</p>
<p>The name of a Graphviz file can be specified on the command line. This graph file will be automatically opened on start-up.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>By default, the layout algorithms that use initial positions given by a node's pos attribute (currently, fdp and neato) assume the coordinates are in inches. Frequently, the input graph has these in points, especially if the graph is output by a Graphviz layout algorithm. This flag can be used to scale the coordinates from points to inches.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-?</b></dt> 
<dd>Prints usage information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Arif Bilgin &lt;arif@research.att.com&gt; <br/> Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dot/">dot</a>(1)</p>
