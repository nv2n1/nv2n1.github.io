---
title: "RDF::Query::Algebra::Triple(3)"
name: "rdf-query-algebra-triple"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra-triple/"
description: "RDF::Query::Algebra::Triple – Algebra class for Triple patterns"
---

<p>RDF::Query::Algebra::Triple – Algebra class for Triple patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra::Triple version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Algebra class.</p>
<dl> 
<dt>&quot;new ( $s, $p, $o )&quot;</dt> 
<dd>Returns a new Triple structure.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this algebra expression.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;as_spin ( $model )&quot;</dt> 
<dd>Adds statements to the given model to represent this algebra object in the SPARQL Inferencing Notation (&lt;http://www.spinrdf.org/&gt;).</dd> 
<dt>&quot;referenced_blanks&quot;</dt> 
<dd>Returns a list of the blank node names used in this algebra expression.</dd> 
<dt>&quot;subsumes ( $pattern )&quot;</dt> 
<dd>Returns true if the triple subsumes the pattern, false otherwise.</dd> 
<dt>&quot;bf ()&quot;</dt> 
<dd>Returns a string representing the state of the nodes of the triple (bound or free).</dd> 
<dt>&quot;distinguish_bnode_variables&quot;</dt> 
<dd>Returns a new Quad object with blank nodes replaced by distinguished variables.</dd> 
<dt>&quot;label ( $label =&gt; $value )&quot;</dt> 
<dd>Sets the named $label to $value for this triple object. If no $value is given, returns the current label value, or undef if none exists.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
