---
title: "RDF::Query::Algebra::Path(3)"
name: "rdf-query-algebra-path"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-path/"
description: "RDF::Query::Algebra::Path – Algebra class for path patterns"
---

<p>RDF::Query::Algebra::Path – Algebra class for path patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Path version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $start, [ $op, @paths ], $end, $graph )&quot;</dt> 
<dd>Returns a new Path structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;path&quot;</dt> 
<dd>Returns the path description for this path expression.</dd> 
<dt>&quot;start&quot;</dt> 
<dd>Returns the path origin node.</dd> 
<dt>&quot;end&quot;</dt> 
<dd>Returns the path destination node.</dd> 
<dt>&quot;graph&quot;</dt> 
<dd>Returns the named graph.</dd> 
<dt>&quot;distinguish_bnode_variables&quot;</dt> 
<dd>Returns a new Path object with blank nodes replaced by distinguished variables.</dd> 
<dt>&quot;bounded_length&quot;</dt> 
<dd>Returns true if the path is of bounded length.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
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
