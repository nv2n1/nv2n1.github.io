---
title: "RDF::Query::Expression::Unary(3)"
name: "rdf-query-expression-unary"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-expression-unary/"
description: "RDF::Query::Expression::Unary – Class for unary expressions"
---

<p>RDF::Query::Expression::Unary – Class for unary expressions</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Expression::Unary version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Expression class.</p>
<dl> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;evaluate ( $query, \%bound )&quot;</dt> 
<dd>Evaluates the expression using the supplied bound variables. Will return a RDF::Query::Node object.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
