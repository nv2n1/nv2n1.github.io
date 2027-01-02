---
title: "rdfpipe(1)"
name: "rdfpipe"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdfpipe/"
description: "rdfpipe: – parsing RDF in different formats and serializing the resulting graph to a chosen format"
---

<p>rdfpipe: – parsing RDF in different formats and serializing the resulting graph to a chosen format</p> <h2>SYNOPSIS</h2>
<pre><code>rdfpipe [-h] [-i INPUT_FORMAT] [-o OUTPUT_FORMAT] [--ns=PFX=NS ...] [-] [FILE ...]</code></pre><h2>DESCRIPTION</h2>
<p>A commandline tool for parsing RDF in different formats and serializing the resulting graph to a chosen format. Reads file system paths, URLs or from stdin if '-' is given. The result is serialized to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b> INPUT_FORMAT, <b>--input-format</b>=<i>INPUT_FORMAT</i></dt> 
<dd>Format of the input document(s). Available input formats are: application/trix, xml, n3, turtle, microdata, application/svg+xml, mdata, nquads, rdfa, trix, application/xhtml+xml, rdfa1.1, application/n-quads, hturtle, rdfa1.0, text/n3, text/html, text/turtle, application/rdf+xml, html, application/n-triples, nt. If no format is given, it will be guessed from the file name extension. Keywords to parser can be given after format like: FORMAT:(+)KW1,-KW2,KW3=VALUE.</dd> 
<dt><b>-o</b> OUTPUT_FORMAT, <b>--output-format</b>=<i>OUTPUT_FORMAT</i></dt> 
<dd>Format of the graph serialization. Available output formats are: turtle, n3, text/n3, trig, pretty-xml, nt, application/rdf+xml, application/n-triples, application/n-quads, nquads, application/trix, xml, text/turtle, trix. Default format is: 'n3'. Keywords to serializer can be given after format like: FORMAT:(+)KW1,-KW2,KW3=VALUE.</dd> 
<dt><b>--ns</b>=<i>PREFIX=NAMESPACE</i></dt> 
<dd>Register a namespace binding (QName prefix to a base URI). This can be used more than once.</dd> 
<dt><b>--no-guess</b></dt> 
<dd>Don't guess format based on file suffix.</dd> 
<dt><b>--no-out</b></dt> 
<dd>Don't output the resulting graph (useful for checking validity of input).</dd> 
<dt><b>-w</b>, <b>--warn</b></dt> 
<dd>Output warnings to stderr (by default only critical errors).</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Olivier Berger &lt;obergix@debian.org&gt;, for the Debian distribution.</p>
