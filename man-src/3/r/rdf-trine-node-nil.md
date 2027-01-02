---
title: "RDF::Trine::Node::Nil(3)"
name: "rdf-trine-node-nil"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-node-nil/"
description: "RDF::Trine::Node::Nil – RDF Node class for the nil node"
---

<p>RDF::Trine::Node::Nil – RDF Node class for the nil node</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Node::Nil version 1.019</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Node class.</p>
<dl> 
<dt>&quot;new ()&quot;</dt> 
<dd>Returns the nil-valued node.</dd> 
<dt>&quot;is_nil&quot;</dt> 
<dd>Returns true if this object is the nil-valued node.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this nil node.</dd> 
<dt>&quot;as_ntriples&quot;</dt> 
<dd>Returns the N-Triples serialization of the nil node's IRI &lt;tag:gwilliams@cpan.org,2010-01-01:RT:NIL&gt;.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type string of this node.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>Returns the empty string.</dd> 
<dt>&quot;equal ( $node )&quot;</dt> 
<dd>Returns true if the two nodes are equal, false otherwise.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
