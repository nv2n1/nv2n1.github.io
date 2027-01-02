---
title: "RDF::Query::Algebra::Aggregate(3)"
name: "rdf-query-algebra-aggregate"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-aggregate/"
description: "RDF::Query::Algebra::Aggregate – Algebra class for aggregate patterns"
---

<p>RDF::Query::Algebra::Aggregate – Algebra class for aggregate patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Aggregate version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $pattern, \@groupby, $alias =&quot; [$op =&gt; $col] )&gt;</dt> 
 
<dt>&quot;new ( $pattern, \@groupby, expressions =&quot; [ $alias =&gt; [$op, \%options, @cols] ] )&gt;</dt> 
<dd>Returns a new Aggregate structure. Groups by the named bindings in @groupby, and returns new bindings for the named $alias for the operation $op on column $col. <p>$op may be one of: COUNT, MIN, MAX, SUM.</p> </dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the aggregates pattern.</dd> 
<dt>&quot;groupby&quot;</dt> 
<dd>Returns the aggregate's GROUP BY binding names.</dd> 
<dt>&quot;ops&quot;</dt> 
<dd>Returns a list of tuples as ARRAY refs containing &quot;$alias, $op, @cols&quot;.</dd> 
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
