---
title: "RDF::Query::Algebra::Quad(3)"
name: "rdf-query-algebra-quad"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-quad/"
description: "RDF::Query::Algebra::Quad – Algebra class for Quad patterns"
---

<p>RDF::Query::Algebra::Quad – Algebra class for Quad patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Quad version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $s, $p, $o, $g )&quot;</dt> 
<dd>Returns a new Quad structure.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;referenced_blanks&quot;</dt> 
<dd>Returns a list of the blank node names used in this algebra expression.</dd> 
<dt>&quot;qualify_uris ( \%namespaces, $base_uri )&quot;</dt> 
<dd>Returns a new algebra pattern where all referenced Resource nodes representing QNames (ns:local) are qualified using the supplied %namespaces.</dd> 
<dt>&quot;bf ()&quot;</dt> 
<dd>Returns a string representing the state of the nodes of the triple (bound or free).</dd> 
<dt>&quot;distinguish_bnode_variables&quot;</dt> 
<dd>Returns a new Quad object with blank nodes replaced by distinguished variables.</dd> 
<dt>&quot;label ( $label =&gt; $value )&quot;</dt> 
<dd>Sets the named $label to $value for this quad object. If no $value is given, returns the current label value, or undef if none exists.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
