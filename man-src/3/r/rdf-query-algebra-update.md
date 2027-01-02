---
title: "RDF::Query::Algebra::Update(3)"
name: "rdf-query-algebra-update"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-update/"
description: "RDF::Query::Algebra::Update – Algebra class for UPDATE operations"
---

<p>RDF::Query::Algebra::Update – Algebra class for UPDATE operations</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Update version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $delete_template, $insert_template, $pattern, \%dataset, $data_only_flag )&quot;</dt> 
<dd>Returns a new UPDATE structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;referenced_blanks&quot;</dt> 
<dd>Returns a list of the blank node names used in this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
 
<dt>&quot;delete_template&quot;</dt> 
 
<dt>&quot;insert_template&quot;</dt> 
 
<dt>&quot;pattern&quot;</dt> 
 
<dt>&quot;dataset&quot;</dt> 
 
<dt>&quot;data_only&quot;</dt> 
 
<dt>&quot;check_duplicate_blanks&quot;</dt> 
<dd>Returns true if blank nodes respect the SPARQL rule of no blank-label re-use across BGPs, otherwise throws a RDF::Query::Error::QueryPatternError exception.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
