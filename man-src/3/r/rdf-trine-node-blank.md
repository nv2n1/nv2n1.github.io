---
title: "RDF::Trine::Node::Blank(3)"
name: "rdf-trine-node-blank"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-node-blank/"
description: "RDF::Trine::Node::Blank – RDF Node class for blank nodes"
---

<p>RDF::Trine::Node::Blank – RDF Node class for blank nodes</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Node::Blank version 1.019</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Node class.</p>
<dl> 
<dt>&quot;new ( $name )&quot;</dt> 
<dd>Returns a new Blank structure.</dd> 
<dt>&quot;blank_identifier&quot;</dt> 
<dd>Returns the identifier of the blank node.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>Returns the blank identifier.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this blank node.</dd> 
<dt>&quot;as_ntriples&quot;</dt> 
<dd>Returns the node in a string form suitable for NTriples serialization.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string representation of the node.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type string of this node.</dd> 
<dt>&quot;equal ( $node )&quot;</dt> 
<dd>Returns true if the two nodes are equal, false otherwise.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
