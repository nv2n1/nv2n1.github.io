---
title: "RDF::Trine::Node::Resource(3)"
name: "rdf-trine-node-resource"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-node-resource/"
description: "RDF::Trine::Node::Resource – RDF Node class for IRI resources"
---

<p>RDF::Trine::Node::Resource – RDF Node class for IRI resources</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Node::Resource version 1.019</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Node class.</p>
<dl> 
<dt>&quot;new ( $iri, [ $base_uri ] )&quot;</dt> 
<dd>Returns a new Resource structure.</dd> 
<dt>&quot;uri_value&quot;</dt> 
<dd>Returns the URI/IRI value of this resource.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>Returns the URI/IRI value.</dd> 
<dt>&quot;uri ( $uri )&quot;</dt> 
<dd>Returns the URI value of this resource, optionally updating the URI.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this resource.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string representation of the node.</dd> 
<dt>&quot;as_ntriples&quot;</dt> 
<dd>Returns the node in a string form suitable for NTriples serialization. If the IRI contains punycode, it will be decoded and serialized as unicode codepoints.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type string of this node.</dd> 
<dt>&quot;equal ( $node )&quot;</dt> 
<dd>Returns true if the two nodes are equal, false otherwise.</dd> 
<dt>&quot;qname&quot;</dt> 
<dd>If the IRI can be split into a namespace and local part for construction of a QName, returns a list containing these two parts. Otherwise throws an exception.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
