---
title: "RDF::Query::Node::Literal(3)"
name: "rdf-query-node-literal"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-node-literal/"
description: "RDF::Query::Node::Literal – RDF Node class for literals"
---

<p>RDF::Query::Node::Literal – RDF Node class for literals</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Node::Literal version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Node and RDF::Trine::Node::Literal classes.</p>
<dl> 
<dt>&quot;datetime&quot;</dt> 
<dd>Returns a DateTime object from the literal if the literal value is in W3CDTF format.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this node.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;is_simple_literal&quot;</dt> 
<dd>Returns true if the literal is &quot;simple&quot; -- is a literal without datatype or language.</dd> 
<dt>&quot;is_numeric_type&quot;</dt> 
<dd>Returns true if the literal is a known (xsd) numeric type.</dd> 
<dt>&quot;numeric_value&quot;</dt> 
<dd>Returns the numeric value of the literal (even if the literal isn't a known numeric type.</dd> 
<dt>&quot;type_list&quot;</dt> 
<dd>Returns a two-item list suitable for use as the second and third arguments to RDF::Query::Node::Literal constructor. The two returned values correspond to literal language tag and literal datatype URI, respectively.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
