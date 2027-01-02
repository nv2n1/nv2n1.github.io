---
title: "RDF::Query::Algebra::Sort(3)"
name: "rdf-query-algebra-sort"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-sort/"
description: "RDF::Query::Algebra::Sort – Algebra class for sorting"
---

<p>RDF::Query::Algebra::Sort – Algebra class for sorting</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Sort version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $pattern, [ $dir =&quot; $expr ] )&gt;</dt> 
<dd>Returns a new Sort structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the pattern to be sorted.</dd> 
<dt>&quot;orderby&quot;</dt> 
<dd>Returns the array of ordering definitions.</dd> 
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
<dt>&quot;is_solution_modifier&quot;</dt> 
<dd>Returns true if this node is a solution modifier.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
