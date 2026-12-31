---

title: "edgepaint(1)"
name: "edgepaint"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edgepaint/"
description: "edgepaint – edge coloring to disambiguate crossing edges"
---

<p>edgepaint – edge coloring to disambiguate crossing edges</p> <h2>SYNOPSIS</h2>
<pre><code>[ options ] [ -o outfile ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>edgepaint</b> takes as input a graph in DOT format with node position information (the <i>pos</i> attribute) and colors the edges in a manner making it easier to tell them apart.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>--accuracy=</b><i>e</i></dt> 
<dd>Accuracy with which to find the maximally different coloring for each node with regard to its neighbors. Default <i>e</i> = 0.01.</dd> 
<dt><b>--angle=</b><i>a</i></dt> 
<dd>Color two edges differently if their incidence angle is less than <i>a</i> degrees. Default <i>a</i> = 15.</dd> 
<dt><b>--random_seed=</b><i>s</i></dt> 
<dd>Random seed to use. <i>s</i> must be an integer. If <i>s</i> is negative, we do |<i>s</i>| iterations with different seeds and pick the best.</dd> 
<dt><b>--lightness=</b><i>l1,l2</i></dt> 
<dd>Only applies for the &quot;lab&quot; color scheme: <i>l1</i> and <i>l2</i> must integers, with 0 &lt;= <i>l1</i> &lt;= <i>l2</i> &lt;=100. By default, we use &quot;0,70&quot;.</dd> 
<dt><b>--share_endpoint</b></dt> 
<dd>If this option is specified, edges that share a node are not considered in conflict if they are close to parallel but are on the opposite sides of the node (around 180 degree).</dd> 
<dt><b>-o</b><i> f</i></dt> 
<dd>Write output to file <i>f</i> (default: stdout).</dd> 
<dt><b>--color_scheme=</b><i>c</i></dt> 
<dd>Specifies the color scheme. This can be &quot;rgb&quot;, &quot;gray&quot;, &quot;lab&quot; (default); or a comma-separated list of RGB colors in hex (e.g., &quot;#ff0000,#aabbed,#eeffaa&quot;) representing a palette; or a string specifying a Brewer color scheme (e.g., &quot;accent7&quot;; see https://graphviz.org/doc/info/colors.html#brewer).</dd> 
<dt><b>-v</b></dt> 
<dd>Turns on verbose mode.</dd> 
<dt><b>-?</b></dt> 
<dd>Print usage and exit.  </dd>
</dl> <h2>BUGS</h2>
<p>At present, <b>edgepaint</b> does not handle graphs with loops or directed multiedges. So, a graph with edges <i>a -&gt; b</i> and <i>b -&gt; a</i> is acceptable, but not if it has edges <i>a -&gt; b</i> and <i>a -&gt; b</i> or <i>a -- b</i> and <i>a -- b</i>. Ports are ignored in this analysis, so having <i>a.x -&gt; b</i> and <i>a.y -&gt; b</i> is also not supported.</p> <h2>AUTHOR</h2>
<p>Yifan Hu &lt;yifanhu@yahoo.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gvmap/">gvmap</a>(1), <a href="/docs/linux/man/1-sfdp/">sfdp</a>(1), neato (1), <a href="/docs/linux/man/1-dot/">dot</a>(1)</p>
