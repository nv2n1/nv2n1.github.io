---
title: "RDF::Trine::Node::Literal(3)"
name: "rdf-trine-node-literal"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-node-literal/"
description: "RDF::Trine::Node::Literal – RDF Node class for literals"
---

<p>RDF::Trine::Node::Literal – RDF Node class for literals</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Node::Literal version 1.019</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Node class.</p>
<dl> 
<dt>&quot;new ( $string, $lang, $datatype, $canonical_flag )&quot;</dt> 
<dd>Returns a new Literal structure.</dd> 
<dt>&quot;literal_value&quot;</dt> 
<dd>Returns the string value of the literal.</dd> 
<dt>&quot;literal_value_language&quot;</dt> 
<dd>Returns the language tag of the ltieral.</dd> 
<dt>&quot;literal_datatype&quot;</dt> 
<dd>Returns the datatype of the literal.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>Returns the literal value.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this literal.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string representation of the node.</dd> 
<dt>&quot;as_ntriples&quot;</dt> 
<dd>Returns the node in a string form suitable for NTriples serialization.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type string of this node.</dd> 
<dt>&quot;has_language&quot;</dt> 
<dd>Returns true if this literal is language-tagged, false otherwise.</dd> 
<dt>&quot;has_datatype&quot;</dt> 
<dd>Returns true if this literal is datatyped, false otherwise.</dd> 
<dt>&quot;equal ( $node )&quot;</dt> 
<dd>Returns true if the two nodes are equal, false otherwise.</dd> 
<dt>&quot;canonicalize&quot;</dt> 
<dd>Returns a new literal node object whose value is in canonical form (where applicable).</dd> 
<dt>&quot;canonicalize_literal_value ( $string, $datatype, $warn )&quot;</dt> 
<dd>If $datatype is a recognized datatype, returns the canonical lexical representation of the value $string. Otherwise returns $string. <p>Currently, xsd:integer, xsd:decimal, and xsd:boolean are canonicalized. Additionally, invalid lexical forms for xsd:float, xsd:double, and xsd:dateTime will trigger a warning.</p> </dd> 
<dt>&quot;is_canonical_lexical_form&quot;</dt> 
 
<dt>&quot;is_valid_lexical_form&quot;</dt> 
<dd>Returns true if the node is of a recognized datatype and has a valid lexical form for that datatype. If the lexical form is invalid, returns false. If the datatype is unrecognized, returns zero-but-true.</dd> 
<dt>&quot;is_numeric_type&quot;</dt> 
<dd>Returns true if the literal is a known (xsd) numeric type.</dd> 
<dt>&quot;numeric_value&quot;</dt> 
<dd>Returns the numeric value of the literal (even if the literal isn't a known numeric type.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
