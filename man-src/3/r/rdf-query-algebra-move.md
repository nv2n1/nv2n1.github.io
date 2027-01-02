---
title: "RDF::Query::Algebra::Move(3)"
name: "rdf-query-algebra-move"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-move/"
description: "RDF::Query::Algebra::Move – Algebra class for MOVE operations"
---

<p>RDF::Query::Algebra::Move – Algebra class for MOVE operations</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Move version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $from, $to, $silent )&quot;</dt> 
<dd>Returns a new MOVE structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;referenced_blanks&quot;</dt> 
<dd>Returns a list of the blank node names used in this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
 
<dt>&quot;from&quot;</dt> 
 
<dt>&quot;to&quot;</dt> 
 
<dt>&quot;silent&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
