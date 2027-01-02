---
title: "RDF::Query::Algebra::BasicGraphPattern(3)"
name: "rdf-query-algebra-basicgraphpattern"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-basicgraphpattern/"
description: "RDF::Query::Algebra::BasicGraphPattern – Algebra class for BasicGraphPattern patterns"
---

<p>RDF::Query::Algebra::BasicGraphPattern – Algebra class for BasicGraphPattern patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::BasicGraphPattern version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( @triples )&quot;</dt> 
<dd>Returns a new BasicGraphPattern structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;triples&quot;</dt> 
<dd>Returns a list of triples belonging to this BGP.</dd> 
<dt>&quot;quads&quot;</dt> 
<dd>Returns a list of the (implicit) quads belonging to this BGP.</dd> 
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
<dt>&quot;connected&quot;</dt> 
<dd>Returns true if the pattern is connected through shared variables, false otherwise.</dd> 
<dt>&quot;subsumes ( $pattern )&quot;</dt> 
<dd>Returns true if the bgp subsumes the pattern, false otherwise.</dd> 
<dt>&quot;bf ()&quot;</dt> 
<dd>Returns a string representing the state of the nodes of the triple (bound or free).</dd> 
<dt>&quot;clone&quot;</dt> 
 
<dt>&quot;bind_variables ( \%bound )&quot;</dt> 
<dd>Returns a new algebra pattern with variables named in %bound replaced by their corresponding bound values.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
