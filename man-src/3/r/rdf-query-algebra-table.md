---
title: "RDF::Query::Algebra::Table(3)"
name: "rdf-query-algebra-table"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-table/"
description: "RDF::Query::Algebra::Table – Algebra class for constant table data"
---

<p>RDF::Query::Algebra::Table – Algebra class for constant table data</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Table version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( \@variables, $row1, $row2, ... )&quot;</dt> 
<dd>Returns a new Table structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;variables&quot;</dt> 
<dd>Returns a list of variable names used in this data table.</dd> 
<dt>&quot;rows&quot;</dt> 
<dd>Returns a list of variable bindings belonging to this data table.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the algebra appropriate for display on the command line.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type of this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
