---
title: "RDF::Redland::URINode(3)"
name: "rdf-redland-urinode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-urinode/"
description: "RDF::Redland::URINode – Redland RDF URI Node Class"
---

<p>RDF::Redland::URINode – Redland RDF URI Node Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $node1=new RDF::Redland::URINode("http://example.org/");</code></pre><h2>DESCRIPTION</h2>
<p>This class represents URIs in the RDF graph. See RDF::Redland::Node for the methods on this object.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new URI</dt> 
<dd>Create a new URI node. <i>URI</i> can be either a RDF::Redland::URI object, a perl URI class or a literal string.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Node</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
