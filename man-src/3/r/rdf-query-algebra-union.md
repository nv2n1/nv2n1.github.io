---
title: "RDF::Query::Algebra::Union(3)"
name: "rdf-query-algebra-union"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-union/"
description: "RDF::Query::Algebra::Union – Algebra class for Union patterns"
---

<p>RDF::Query::Algebra::Union – Algebra class for Union patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Union version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $left, $right )&quot;</dt> 
<dd>Returns a new Union structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;first&quot;</dt> 
<dd>Returns the first pattern (LHS) of the union.</dd> 
<dt>&quot;second&quot;</dt> 
<dd>Returns the second pattern (RHS) of the union.</dd> 
<dt>&quot;patterns&quot;</dt> 
<dd>Returns the two patterns belonging to the UNION pattern.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type of this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression.</dd> 
<dt>&quot;potentially_bound&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression that will bind values during execution.</dd> 
<dt>&quot;definite_variables&quot;</dt> 
<dd>Returns a list of the variable names that will be bound after evaluating this algebra expression.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
