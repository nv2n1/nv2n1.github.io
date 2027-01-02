---
title: "RDF::Query::Algebra::GroupGraphPattern(3)"
name: "rdf-query-algebra-groupgraphpattern"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-groupgraphpattern/"
description: "RDF::Query::Algebra::GroupGraphPattern – Algebra class for GroupGraphPattern patterns"
---

<p>RDF::Query::Algebra::GroupGraphPattern – Algebra class for GroupGraphPattern patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::GroupGraphPattern version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( @graph_patterns )&quot;</dt> 
<dd>Returns a new GroupGraphPattern structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;patterns&quot;</dt> 
<dd>Returns a list of the graph patterns in this GGP.</dd> 
<dt>&quot;add_pattern&quot;</dt> 
<dd>Appends a new child pattern to the GGP.</dd> 
<dt>&quot;quads&quot;</dt> 
<dd>Returns a list of the quads belonging to this GGP.</dd> 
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
<dt>&quot;check_duplicate_blanks&quot;</dt> 
<dd>Returns true if blank nodes respect the SPARQL rule of no blank-label re-use across BGPs, otherwise throws a RDF::Query::Error::QueryPatternError exception.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
