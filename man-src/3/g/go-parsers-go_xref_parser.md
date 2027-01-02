---
title: "GO::Parsers::go_xref_parser(3)"
name: "go-parsers-go_xref_parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-parsers-go_xref_parser/"
description: "GO::Parsers::go_xref_parser – This generates Stag event streams from one of the various GO flat file formats (ontology, defs, xref, associations)."
---

<pre>  GO::Parsers::go_xref_parser     - syntax parsing of GO xref flat files (eg eg2go, metacyc2go)
</pre> <h2>SYNOPSIS</h2>
<pre><code>  do not use this class directly; use GO::Parser</code></pre><h2>DESCRIPTION</h2>
<p>This generates Stag event streams from one of the various GO flat file formats (ontology, defs, xref, associations). See GO::Parser for details</p>
<p>Examples of these files can be found at http://www.geneontology.org</p>
<p>A description of the event streams generated follows; Stag or an XML handler can be used to catch these events</p> <h2>GO XREF FILES</h2>
<p>These files have a filename *2go; eg metacyc2go</p>

<pre>  (dbxrefs
   (termdbxref+
     (termacc &quot;s&quot;)
     (dbxref
       (xref_dbname &quot;s&quot;)
       (xref_key &quot;s&quot;))))
</pre>
