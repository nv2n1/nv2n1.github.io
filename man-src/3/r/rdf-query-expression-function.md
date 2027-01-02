---
title: "RDF::Query::Expression::Function(3)"
name: "rdf-query-expression-function"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-expression-function/"
description: "RDF::Query::Expression::Function – Class for Function expressions"
---

<p>RDF::Query::Expression::Function – Class for Function expressions</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Expression::Function version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Expression class.</p>
<dl> 
<dt>&quot;new ( $uri, @arguments )&quot;</dt> 
<dd>Returns a new Expr structure.</dd> 
<dt>&quot;uri&quot;</dt> 
<dd>Returns the URI of the function.</dd> 
<dt>&quot;arguments&quot;</dt> 
<dd>Returns a list of the arguments to the function.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type of this algebra expression.</dd> 
<dt>&quot;qualify_uris ( \%namespaces, $base_uri )&quot;</dt> 
<dd>Returns a new algebra pattern where all referenced Resource nodes representing QNames (ns:local) are qualified using the supplied %namespaces.</dd> 
<dt>&quot;evaluate ( $query, \%bound, $context )&quot;</dt> 
<dd>Evaluates the expression using the supplied bound variables. Will return a RDF::Query::Node object.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
