---
title: "RDF::Query::Algebra::Sequence(3)"
name: "rdf-query-algebra-sequence"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-sequence/"
description: "RDF::Query::Algebra::Sequence – Algebra class for a sequence of algebra operations"
---

<p>RDF::Query::Algebra::Sequence – Algebra class for a sequence of algebra operations</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Sequence version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( @patterns )&quot;</dt> 
<dd>Returns a new Sequence structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;patterns&quot;</dt> 
<dd>Returns a list of patterns belonging to this sequence.</dd> 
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
<dt>&quot;clone&quot;</dt> 
 
<dt>&quot;bind_variables ( \%bound )&quot;</dt> 
<dd>Returns a new algebra pattern with variables named in %bound replaced by their corresponding bound values.</dd> 
<dt>&quot;check_duplicate_blanks&quot;</dt> 
<dd>Returns true if blank nodes respect the SPARQL rule of no blank-label re-use across BGPs, otherwise throws a RDF::Query::Error::QueryPatternError exception.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
