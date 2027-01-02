---
title: "RDF::Query::Node(3)"
name: "rdf-query-node"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-node/"
description: "RDF::Query::Node – Base class for RDF Nodes"
---

<p>RDF::Query::Node – Base class for RDF Nodes</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Node version 2.919.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;is_variable&quot;</dt> 
<dd>Returns true if this RDF node is a variable, false otherwise.</dd> 
<dt>&quot;compare ( $a, $b )&quot;</dt> 
<dd>Returns -1, 0, or 1 if $a is less than, equal to, or greater than $b, respectively, according to the SPARQL sorting rules.</dd> 
<dt>&quot;from_trine ( $node )&quot;</dt> 
<dd>Returns a new RDF::Query::Node object with the same value as $node, a RDF::Trine::Node object. This essentially promotes $node to a node object with extra functionality provided by the RDF::Query package (like SPARQL-defined ordering).</dd> 
<dt>&quot;from_attean ( $node )&quot;</dt> 
<dd>Likewise, but from Attean.</dd> 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the node appropriate for display on the command line. This method is primarily used by the &quot;explain&quot; method of the subclasses of RDF::Query::Plan.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;compare ( $node_a, $node_b )&quot;</dt> 
<dd>Returns -1, 0, or 1 if $node_a sorts less than, equal to, or greater than $node_b in the defined SPARQL ordering, respectively. This function may be used as the function argument to &quot;&lt;sort&quot;&gt;.</dd> 
<dt>&quot;iri ( $iri )&quot;</dt> 
<dd>Returns a RDF::Query::Node::Resource object with the given IRI value.</dd> 
<dt>&quot;blank ( $id )&quot;</dt> 
<dd>Returns a RDF::Query::Node::Blank object with the given identifier.</dd> 
<dt>&quot;literal ( $value, $lang, $dt )&quot;</dt> 
<dd>Returns a RDF::Query::Node::Literal object with the given value and optional language/datatype.</dd> 
<dt>&quot;variable ( $name )&quot;</dt> 
<dd>Returns a RDF::Query::Node::Variable object with the given variable name.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
