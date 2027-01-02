---
title: "rdfs2dot(1)"
name: "rdfs2dot"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdfs2dot/"
description: "rdfs2dot – A commandline tool for drawing RDFS Class diagrams in Graphviz DOT format"
---

<p>rdfs2dot – A commandline tool for drawing RDFS Class diagrams in Graphviz DOT format</p> <h2>SYNOPSIS</h2>
<pre><code>rdfs2dot.py [-f &lt;format&gt;] files...</code></pre><h2>DESCRIPTION</h2>
<p>Read RDFS files given on STDOUT, writes a graph of the RDFS schema in DOT language to stdout</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> specifies parser to use, if not given,</dt> 

</dl> <h2>EXAMPLES</h2>
<p>You can draw the graph of an RDFS file directly:</p>
<p> <br/> rdfs2dot my_rdfs_file.rdf | dot -Tpng | display</p> <h2>AUTHOR</h2>
<p>This manual page was written by Olivier Berger &lt;obergix@debian.org&gt;, for the Debian distribution.</p>
