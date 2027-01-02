---
title: "GO::Parsers::ncbi_taxonomy_parser(3)"
name: "go-parsers-ncbi_taxonomy_parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-parsers-ncbi_taxonomy_parser/"
description: "GO::Parsers::ncbi_taxonomy_parser – See <ftp://ftp.ebi.ac.uk/pub/databases/taxonomy/taxonomy.dat>"
---

<pre>  GO::Parsers::ncbi_taxonomy_parser - Parser for NCBI taxonomy
</pre> <h2>SYNOPSIS</h2>
<pre><code>  do not use this class directly; use GO::Parser</code></pre><h2>DESCRIPTION</h2>
<p>See &lt;ftp://ftp.ebi.ac.uk/pub/databases/taxonomy/taxonomy.dat&gt;</p> <h2>PARSER ARCHITECTURE</h2>
<p>This generates Stag event streams from one of the various GO flat file formats (ontology, defs, xref, associations). See GO::Parser for details</p>
<p>Examples of these files can be found at http://www.geneontology.org</p>
<p>A description of the event streams generated follows; Stag or an XML handler can be used to catch these events</p>
