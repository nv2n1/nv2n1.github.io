---
title: "RDF::Query::Plan::Load(3)"
name: "rdf-query-plan-load"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-load/"
description: "RDF::Query::Plan::Load – Executable query plan for LOAD operations."
---

<p>RDF::Query::Plan::Load – Executable query plan for LOAD operations.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Load version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( $url, $graph )&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;url&quot;</dt> 
<dd>Returns the URL to load data from.</dd> 
<dt>&quot;namedgraph&quot;</dt> 
<dd>Returns the optional graph name to load the data with.</dd> 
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
 
<dt>&quot;is_update&quot;</dt> 
<dd>Returns true if the plan represents an update operation.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
