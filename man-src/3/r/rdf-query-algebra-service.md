---
title: "RDF::Query::Algebra::Service(3)"
name: "rdf-query-algebra-service"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-service/"
description: "RDF::Query::Algebra::Service – Algebra class for SERVICE (federation) patterns"
---

<p>RDF::Query::Algebra::Service – Algebra class for SERVICE (federation) patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Service version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $endpoint, $pattern, $silent )&quot;</dt> 
<dd>Returns a new Service structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;endpoint&quot;</dt> 
<dd>Returns the endpoint resource of the named graph expression.</dd> 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the graph pattern of the named graph expression.</dd> 
<dt>&quot;silent&quot;</dt> 
<dd>Returns true if the service operation is to ignore errors during execution.</dd> 
<dt>&quot;lhs&quot;</dt> 
<dd>If the SERVCE operation uses a variable endpoint, then it is considered a binary operator, executing the left-hand-side pattern first, and using results from it to bind endpoint URL values to use in SERVICE evaluation.</dd> 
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
<dt>&quot;qualify_uris ( \%namespaces, $base_uri )&quot;</dt> 
<dd>Returns a new algebra pattern where all referenced Resource nodes representing QNames (ns:local) are qualified using the supplied %namespaces.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
