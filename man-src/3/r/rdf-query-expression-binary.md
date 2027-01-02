---
title: "RDF::Query::Expression::Binary(3)"
name: "rdf-query-expression-binary"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-expression-binary/"
description: "RDF::Query::Expression::Binary – Algebra class for binary expressions"
---

<p>RDF::Query::Expression::Binary – Algebra class for binary expressions</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Expression::Binary version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Expression class.</p>
<dl> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;evaluate ( $query, \%bound )&quot;</dt> 
<dd>Evaluates the expression using the supplied bound variables. Will return a RDF::Query::Node object.</dd> 
<dt>&quot;promote_type ( $op, $lhs_datatype, $rhs_datatype )&quot;</dt> 
<dd>Returns the XSD type URI (as a string) for the resulting value of performing the supplied operation on arguments of the indicated XSD types.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
