---

title: "prune(1)"
name: "prune"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prune/"
description: "prune – Prune directed graphs"
---

<p>prune – Prune directed graphs</p> <h2>SYNOPSIS</h2>
<pre><code>prune [ -n node ] [ -N attrspec ] [ -v ] [ -(h|?) ] [ files ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>prune</b> reads directed graphs in the same format used by <b><a href="/docs/linux/man/1-dot/">dot</a>(1)</b> and removes subgraphs rooted at nodes specified on the command line via options. These nodes themselves will not be removed, but can be given attributes so that they can be easily located by a graph stream editor such as <b><a href="/docs/linux/man/1-gvpr/">gvpr</a>(1).</b> <b>prune</b> correctly handles cycles, loops and multi‐edges.</p>
<p>Both options can appear multiple times on the command line. All subgraphs rooted at the respective nodes given will then be processed. If a node does not exist, <b>prune</b> will skip it and print a warning message to stderr. If multiple attributes are given, they will be applied to all nodes that have been processed. <b>prune</b> writes the result to the stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b><i> name</i></dt> 
<dd>Specifies name of node to prune.</dd> 
<dt><b>-N</b><i> attrspec</i></dt> 
<dd>Specifies attribute that will be set (or changed if it exists) for any pruned node. <i>attrspec</i> is a string of the form <i>attr</i>=<i>value.</i></dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-h</b> <b>-?</b></dt> 
<dd>Prints the usage and exits.</dd>
</dl> <h2>EXAMPLES</h2>
<p>An input graph <i>test.gv</i> of the form</p>
<p>	digraph DG { <br/> A -&gt; B; <br/> A -&gt; C;</p>
<p>	 B -&gt; D; <br/> B -&gt; E; <br/> }</p>
<p>, processed by the command</p>
<p>	prune -n B test.gv</p>
<p>would produce the following output (the actual code might be formatted in a slightly different way).</p>
<p>	digraph DG { <br/> A -&gt; B; <br/> A -&gt; C; <br/> }</p>
<p>Another input graph <i>test.gv</i> of the form</p>
<p>	digraph DG { <br/> A -&gt; B; <br/> A -&gt; C;</p>
<p>	 B -&gt; D; <br/> B -&gt; E;</p>
<p>	 C -&gt; E; <br/> }</p>
<p>(note the additional edge from <i>C</i> to <i>E</i> ), processed by the command</p>
<p>	prune -n B -N color=red test.gv</p>
<p>results in</p>
<p>	digraph DG { <br/> B [color=red]; <br/> A -&gt; B; <br/> A -&gt; C; <br/> C -&gt; E; <br/> }</p>
<p>Node <i>E</i> has not been removed since its second parent <i>C</i> is not being pruned.</p>
 <h2>EXIT STATUS</h2>
<p><b>prune</b> returns 0 on successful completion. It returns 1 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dot/">dot</a></b>(1), <b><a href="/docs/linux/man/1-gvpr/">gvpr</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Marcus Harnisch &lt;marcus.harnisch@gmx.net&gt;</p>
