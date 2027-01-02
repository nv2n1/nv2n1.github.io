---
title: "rdf2dot(1)"
name: "rdf2dot"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdf2dot/"
description: "rdf2dot – A commandline tool for drawing RDF graphs in Graphviz DOT format"
---

<p>rdf2dot – A commandline tool for drawing RDF graphs in Graphviz DOT format</p> <h2>SYNOPSIS</h2>
<pre><code>rdf2dot.py [-f &lt;format&gt;] files...</code></pre><h2>DESCRIPTION</h2>
<p>Read RDF files given on STDOUT, writes a graph of the resources in DOT language to stdout</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> specifies parser to use, if not given,</dt> 

</dl> <h2>EXAMPLES</h2>
<p>You can draw the graph of an RDF file directly:</p>
<p> <br/> rdf2dot my_rdf_file.rdf | dot -Tpng | display</p> <h2>AUTHOR</h2>
<p>This manual page was written by Olivier Berger &lt;obergix@debian.org&gt;, for the Debian distribution.</p>
