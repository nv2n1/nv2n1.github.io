---
title: "springgraph(1)"
name: "springgraph"
section: "1"
letter: "s"
url: "/docs/linux/man/1-springgraph/"
description: "springgraph – renders a graph from a .dot file"
---

<p>springgraph – renders a graph from a .dot file</p> <h2>SYNOPSIS</h2>
<pre><code>springgraph [OPTIONS] &lt; input-file.dot &gt; output-file.png</code></pre><h2>DESCRIPTION</h2>
<p>Springgraph will read in a .dot file description of a graph, which, for each node, specifies its name and which other nodes it is connected to, and then renders a graph. The output is a PNG file. Each node is drawn as an ellipse, and each connection is drawn as an arrow. The node placement is a result of all of the nodes moving away from each other, while all nodes which are connected move toward each other. This movement is repeated until it stabilizes.</p>
<p>Springgraph was written as an alternative to neato, which is part of graphviz. It attempts to read the same .dot files used by graphviz, but currently only supports a limited number of node attributes (label and fillcolor) and can only handle two nodes per edge definition (&quot;node1 -&gt; node2&quot;, not &quot;node1 -&gt; node2 -&gt; node3&quot;).</p> <h2>OPTIONS</h2>
<p><i>springgraph</i> accepts the following options:</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>Create a file that can be rendered with POV-Ray</dd> 
<dt><b>-v</b></dt> 
<dd>create a VRML file</dd> 
<dt><b>-s</b></dt> 
<dd>this option specifies the scale. All of the node locations are multiplied by this. Increase the scale to eliminate node overlaps. Decrease the scale to make the graph smaller.</dd> 
<dt><b>-t</b></dt> 
<dd>make the background of the resulting image transparent.</dd> 
<dt><b>-b</b></dt> 
<dd>set background color of image, specify it in the form RRGGBB, in hex digits, e.g. FFFFFF is white, 000000 is black, FF0000 is red, ...</dd> 
<dt><b>-l</b></dt> 
<dd>set the line color, same format as the background color</dd> 
<dt><b>-h</b></dt> 
<dd>display usage synopsis</dd>
</dl> <h2>EXAMPLE</h2><p> digraph { <br/> &quot;rene&quot; -&gt; &quot;myon&quot;; <br/> &quot;mvo&quot; -&gt; &quot;rene&quot;; <br/> }</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-neato/">neato</a>(1) sig2dot(1) http://www.graphviz.org/Documentation.php http://www.graphviz.org/cvs/doc/info/lang.html</p> <h2>AUTHOR</h2>
<p>This manual page was written by Kevin M. Rosenberg &lt;kmr@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
