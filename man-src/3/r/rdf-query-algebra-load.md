---
title: "RDF::Query::Algebra::Load(3)"
name: "rdf-query-algebra-load"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-load/"
description: "RDF::Query::Algebra::Load – Algebra class for LOAD operations"
---

<p>RDF::Query::Algebra::Load – Algebra class for LOAD operations</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Load version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $url )&quot;</dt> 
<dd>Returns a new LOAD structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;referenced_blanks&quot;</dt> 
<dd>Returns a list of the blank node names used in this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
 
<dt>&quot;url&quot;</dt> 
 
<dt>&quot;graph&quot;</dt> 
 
<dt>&quot;silent&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
