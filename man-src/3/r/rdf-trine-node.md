---
title: "RDF::Trine::Node(3)"
name: "rdf-trine-node"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-node/"
description: "RDF::Trine::Node – Base class for RDF Nodes"
---

<p>RDF::Trine::Node – Base class for RDF Nodes</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Node version 1.019</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;ntriples_escape ( $value )&quot;</dt> 
<dd>Returns the passed string value with special characters (control characters, Unicode, etc.) escaped, suitable for printing inside an N-Triples or Turtle encoded literal.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;is_node&quot;</dt> 
<dd>Returns true if this object is a RDF node, false otherwise.</dd> 
<dt>&quot;is_nil&quot;</dt> 
<dd>Returns true if this object is the nil-valued node.</dd> 
<dt>&quot;is_blank&quot;</dt> 
<dd>Returns true if this RDF node is a blank node, false otherwise.</dd> 
<dt>&quot;is_resource&quot;</dt> 
<dd>Returns true if this RDF node is a resource, false otherwise.</dd> 
<dt>&quot;is_literal&quot;</dt> 
<dd>Returns true if this RDF node is a literal, false otherwise.</dd> 
<dt>&quot;is_variable&quot;</dt> 
<dd>Returns true if this RDF node is a variable, false otherwise.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns the node in a string form.</dd> 
<dt>&quot;as_ntriples&quot;</dt> 
<dd>Returns the node in a string form suitable for NTriples serialization.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE serialization of the node.</dd> 
<dt>&quot;equal ( $node )&quot;</dt> 
<dd>Returns true if the two nodes are equal, false otherwise.</dd> 
<dt>&quot;compare ( $node_a, $node_b )&quot;</dt> 
<dd>Returns -1, 0, or 1 if $node_a sorts less than, equal to, or greater than $node_b in the defined SPARQL ordering, respectively. This function may be used as the function argument to &quot;&lt;sort&quot;&gt;.</dd> 
<dt>&quot;as_hashref&quot;</dt> 
<dd>Returns a hashref representing the node in an RDF/JSON-like manner. <p>See &quot;as_hashref&quot; at RDF::Trine::Model for full documentation of the hashref format.</p> </dd> 
<dt>&quot;from_sse ( $string, $context )&quot;</dt> 
<dd>Parses the supplied SSE-encoded string and returns a RDF::Trine::Node object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
