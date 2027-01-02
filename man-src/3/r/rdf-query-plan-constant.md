---
title: "RDF::Query::Plan::Constant(3)"
name: "rdf-query-plan-constant"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-constant/"
description: "RDF::Query::Plan::Constant – Executable query plan for Constants."
---

<p>RDF::Query::Plan::Constant – Executable query plan for Constants.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Constant version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( @variable_bindings )&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;bindings&quot;</dt> 
<dd>Returns a list of the variable bindings for this constant result set.</dd> 
<dt>&quot;is_unit&quot;</dt> 
<dd>Returns true if this constant result set is comprised of a single, empty variable binding.</dd> 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;size&quot;</dt> 
 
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
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
