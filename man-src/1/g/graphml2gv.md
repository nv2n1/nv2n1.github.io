---

title: "graphml2gv(1)"
name: "graphml2gv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-graphml2gv/"
description: "graphml2gv – GRAPHML-DOT converter"
---

<p>graphml2gv – GRAPHML-DOT converter</p> <h2>SYNOPSIS</h2>
<pre><code>graphml2gv [ -?v ] [ -ggname ] [ -ooutfile ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>graphml2gv</b> converts a graph specified in the GRAPHML format to a graph in the GV (formerly DOT) format.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Turns on verbose mode</dd> 
<dt><b>-?</b></dt> 
<dd>Prints usage information and exits.</dd> 
<dt><b>-g</b><i>gname</i></dt> 
<dd>The string <i>gname</i> is used as the name of the generated graph. If multiple graphs are generated, subsequent graphs use the name <i>gname</i> appended with an integer.</dd> 
<dt><b>-o</b><i>outfile</i></dt> 
<dd>Prints output to the file <i>outfile</i>. If not given, <b>graphml2gv</b> uses stdout.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>files</i></dt> 
<dd>Names of files containing 1 or more graphs in GRAPHML. If no <i>files</i> operand is specified, the standard input will be used.</dd>
</dl> <h2>RETURN CODES</h2>
<p>Return <b>0</b> if there were no problems during conversion; and non-zero if any error occurred.</p> <h2>LIMITATIONS</h2>
<p>As both the graph and graphics models of GV and GML differ significantly, the conversion can only be at best approximate. In particular, GV currently has no notion of hyperedges or edges containing graphs.</p>
<p>At present, <b>graphml2gv</b> only supports the basic graph topology. Specifically, the &lt;KEY&gt; and &lt;DATA&gt; elements are not handled, though they could be.</p> <h2>AUTHORS</h2>
<p>Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dot/">dot</a>(1), libcgraph(3)</p>
