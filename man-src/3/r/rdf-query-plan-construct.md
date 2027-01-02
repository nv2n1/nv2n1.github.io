---
title: "RDF::Query::Plan::Construct(3)"
name: "rdf-query-plan-construct"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-construct/"
description: "RDF::Query::Plan::Construct – Executable query plan for constructing a graph from a set of variable bindings."
---

<p>RDF::Query::Plan::Construct – Executable query plan for constructing a graph from a set of variable bindings.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Construct version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( $plan, \@triples )&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the query plan that will be used to produce the variable bindings for constructing the new graph.</dd> 
<dt>&quot;triples&quot;</dt> 
<dd>Returns the triples that are to be used in constructing the new graph for each variable binding.</dd> 
<dt>&quot;distinct&quot;</dt> 
<dd>Returns true if the pattern is guaranteed to return distinct results.</dd> 
<dt>&quot;ordered&quot;</dt> 
<dd>Returns true if the pattern is guaranteed to return ordered results.</dd> 
<dt>&quot;plan_node_name&quot;</dt> 
<dd>Returns the string name of this plan node, suitable for use in serialization.</dd> 
<dt>&quot;plan_prototype&quot;</dt> 
<dd>Returns a list of scalar identifiers for the type of the content (children) nodes of this plan node. See RDF::Query::Plan for a list of the allowable identifiers.</dd> 
<dt>&quot;plan_node_data&quot;</dt> 
<dd>Returns the data for this plan node that corresponds to the values described by the signature returned by &quot;plan_prototype&quot;.</dd> 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the query plan appropriate for display on the command line.</dd> 
<dt>&quot;graph ( $g )&quot;</dt> 
 
<dt>&quot;as_iterator ( $context )&quot;</dt> 
<dd>Returns an RDF::Trine::Iterator object for the current (already executed) plan.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
