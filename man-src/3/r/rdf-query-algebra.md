---
title: "RDF::Query::Algebra(3)"
name: "rdf-query-algebra"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-algebra/"
description: "RDF::Query::Algebra – Base class for Algebra expressions"
---

<p>RDF::Query::Algebra – Base class for Algebra expressions</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Algebra version 2.919.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;potentially_bound&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression that will bind values during execution.</dd> 
<dt>&quot;referenced_blanks&quot;</dt> 
<dd>Returns a list of the blank node names used in this algebra expression.</dd> 
<dt>&quot;referenced_functions&quot;</dt> 
<dd>Returns a list of the Function URIs used in this algebra expression.</dd> 
<dt>&quot;check_duplicate_blanks&quot;</dt> 
<dd>Returns true if blank nodes respect the SPARQL rule of no blank-label re-use across BGPs, otherwise throws a RDF::Query::Error::QueryPatternError exception.</dd> 
<dt>&quot;qualify_uris ( \%namespaces, $base_uri )&quot;</dt> 
<dd>Returns a new algebra pattern where all referenced Resource nodes representing QNames (ns:local) are qualified using the supplied %namespaces.</dd> 
<dt>&quot;bind_variables ( \%bound )&quot;</dt> 
<dd>Returns a new algebra pattern with variables named in %bound replaced by their corresponding bound values.</dd> 
<dt>&quot;is_solution_modifier&quot;</dt> 
<dd>Returns true if this node is a solution modifier.</dd> 
<dt>&quot;subpatterns_of_type ( $type [, $block] )&quot;</dt> 
<dd>Returns a list of Algebra patterns matching $type (tested with &quot;isa&quot;). If $block is given, then matching stops descending a subtree if the current node is of type $block, continuing matching on other subtrees. This list includes the current algebra object if it matches $type, and is generated in infix order.</dd> 
<dt>&quot;from_sse ( $sse, \%context )&quot;</dt> 
<dd>Given an SSE serialization, returns the corresponding algebra expression.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;triple ( $subj, $pred, $obj )&quot;</dt> 
<dd>Returns a RDF::Query::Algebra::Triple object with the supplied node objects.</dd> 
<dt>&quot;bgp ( @triples )&quot;</dt> 
<dd>Returns a RDF::Query::Algebra::BasicGraphPattern object with the supplied triples.</dd> 
<dt>&quot;ggp ( @patterns )&quot;</dt> 
<dd>Returns a RDF::Query::Algebra::GroupGraphPattern object with the supplied algebra patterns.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
