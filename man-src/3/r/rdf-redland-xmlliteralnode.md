---
title: "RDF::Redland::XMLLiteralNode(3)"
name: "rdf-redland-xmlliteralnode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-xmlliteralnode/"
description: "RDF::Redland::XMLLiteralNode – Redland RDF URI Node Class"
---

<p>RDF::Redland::XMLLiteralNode – Redland RDF URI Node Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $node1=new RDF::Redland::XMLLiteralNode("&lt;tag&gt;content&lt;/tag&gt;");</code></pre><h2>DESCRIPTION</h2>
<p>This class represents RDF Typed Literals for XML in the RDF graph. See RDF::Redland::Node for the methods on this object.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new STRING</dt> 
<dd>Create a new XML datatyped literal node for the XML in <i>STRING</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Node</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
