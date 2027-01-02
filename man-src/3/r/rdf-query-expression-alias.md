---
title: "RDF::Query::Expression::Alias(3)"
name: "rdf-query-expression-alias"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-expression-alias/"
description: "RDF::Query::Expression::Alias – Class for aliasing expressions with variable names"
---

<p>RDF::Query::Expression::Alias – Class for aliasing expressions with variable names</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Expression::Alias version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Expression class.</p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>Returns the variable name of the aliased expression.</dd> 
<dt>&quot;alias&quot;</dt> 
<dd>Returns the variable object of the aliased expression.</dd> 
<dt>&quot;expression&quot;</dt> 
<dd>Returns the expression object of the aliased expression.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;evaluate ( $query, \%bound, $context )&quot;</dt> 
<dd>Evaluates the expression using the supplied bound variables. Will return a RDF::Query::Node object.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the alias as a nested set of plain data structures (no objects).</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
