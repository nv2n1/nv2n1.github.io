---
title: "RDF::Redland::LiteralNode(3)"
name: "rdf-redland-literalnode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-literalnode/"
description: "RDF::Redland::LiteralNode – Redland RDF Literal Node Class"
---

<p>RDF::Redland::LiteralNode – Redland RDF Literal Node Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $node1=new RDF::Redland::LiteralNode("Hello, World!");
  my $node2=new RDF::Redland::LiteralNode("Bonjour monde!", undef, "fr");</code></pre><h2>DESCRIPTION</h2>
<p>This class represents RDF literal and Typed Literals in the RDF graph. See RDF::Redland::Node for the methods on this object.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new STRING [DATATYPE [XML_LANGUAGE]]</dt> 
<dd>Create a new literal node for a literal value <i>STRING</i>. Optional datatype URI <i>DATATYPE</i> (RDF::Redland::URI, perl URI or string) and language (xml:lang attribute) <i>XML_LANGUAGE</i> may also be given.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Node</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
