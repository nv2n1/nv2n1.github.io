---
title: "GO::Parsers::go_ont_parser(3)"
name: "go-parsers-go_ont_parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-parsers-go_ont_parser/"
description: "GO::Parsers::go_ont_parser – This generates Stag event streams from one of the various GO flat file formats (ontology, defs, xref, associations)."
---

<pre>  GO::Parsers::go_ont_parser     - syntax parsing of GO .ontology flat files
</pre> <h2>SYNOPSIS</h2>
<pre><code>  do not use this class directly; use GO::Parser</code></pre><h2>DESCRIPTION</h2>
<p>This generates Stag event streams from one of the various GO flat file formats (ontology, defs, xref, associations). See GO::Parser for details</p>
<p>Examples of these files can be found at http://www.geneontology.org</p>
<p>A description of the event streams generated follows; Stag or an XML handler can be used to catch these events</p> <h2>GO ONTOLOGY FILES</h2>
<p>These files have the .ontology suffix. The stag-schema for the event streams generated look like this:</p>

<pre>  (ontology
   (source
     (source_type &quot;s&quot;)
     (source_path &quot;s&quot;)
     (source_mtime &quot;i&quot;))
   (term+
     (id &quot;s&quot;)
     (name &quot;s&quot;)
     (is_root? &quot;i&quot;)
     (relationship+
       (type &quot;s&quot;)
       (to &quot;s&quot;))
     (dbxref*
       (dbname &quot;s&quot;)
       (acc &quot;s&quot;))
     (synonym* &quot;s&quot;)
     (secondaryid* &quot;s&quot;)
     (is_obsolete? &quot;i&quot;)))
</pre>
