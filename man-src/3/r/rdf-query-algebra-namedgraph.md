---
title: "RDF::Query::Algebra::NamedGraph(3)"
name: "rdf-query-algebra-namedgraph"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-namedgraph/"
description: "RDF::Query::Algebra::NamedGraph – Algebra class for NamedGraph patterns"
---

<p>RDF::Query::Algebra::NamedGraph – Algebra class for NamedGraph patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::NamedGraph version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $graph, $pattern )&quot;</dt> 
<dd>Returns a new NamedGraph structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;graph&quot;</dt> 
<dd>Returns the graph node of the named graph expression.</dd> 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the graph pattern of the named graph expression.</dd> 
<dt>&quot;quads&quot;</dt> 
<dd>Returns a list of the quads belonging to this NamedGraph.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the algebra appropriate for display on the command line.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;as_spin ( $model )&quot;</dt> 
<dd>Adds statements to the given model to represent this algebra object in the SPARQL Inferencing Notation (&lt;http://www.spinrdf.org/&gt;).</dd> 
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
<dt>&quot;check_duplicate_blanks&quot;</dt> 
<dd>Returns true if blank nodes respect the SPARQL rule of no blank-label re-use across BGPs, otherwise throws a RDF::Query::Error::QueryPatternError exception.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
