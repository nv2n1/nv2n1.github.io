---
title: "RDF::Query::Algebra::TimeGraph(3)"
name: "rdf-query-algebra-timegraph"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-timegraph/"
description: "RDF::Query::Algebra::TimeGraph – Algebra class for temporal patterns"
---

<p>RDF::Query::Algebra::TimeGraph – Algebra class for temporal patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::TimeGraph version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $interval, $pattern, $time_triples )&quot;</dt> 
<dd>Returns a new TimeGraph structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;interval&quot;</dt> 
<dd>Returns the time interval node of the temporal graph expression.</dd> 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the graph pattern of the temporal graph expression.</dd> 
<dt>&quot;time_triples&quot;</dt> 
<dd>Returns the triples describing the time interval of the temporal graph.</dd> 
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
