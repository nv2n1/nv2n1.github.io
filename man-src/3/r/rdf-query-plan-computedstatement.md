---
title: "RDF::Query::Plan::ComputedStatement(3)"
name: "rdf-query-plan-computedstatement"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-computedstatement/"
description: "RDF::Query::Plan::ComputedStatement – Executable query plan for computed triples."
---

<p>RDF::Query::Plan::ComputedStatement – Executable query plan for computed triples.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::ComputedStatement version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( @triple )&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;nodes&quot;</dt> 
<dd>Returns a list of the three node objects that comprise the triple pattern this plan will return.</dd> 
<dt>&quot;triple&quot;</dt> 
<dd>Returns a RDF::Trine::Statement object representing the triple pattern this plan will return.</dd> 
<dt>&quot;bf ()&quot;</dt> 
<dd>Returns a string representing the state of the nodes of the triple (bound or free).</dd> 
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
<dt>&quot;graph ( $g )&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
