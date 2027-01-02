---
title: "RDF::Query::Plan::SubSelect(3)"
name: "rdf-query-plan-subselect"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-subselect/"
description: "RDF::Query::Plan::SubSelect – Executable query plan for sub-select queries."
---

<p>RDF::Query::Plan::SubSelect – Executable query plan for sub-select queries.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::SubSelect version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( $query, [ \%logging_keys ] )&quot;</dt> 
<dd>Returns a new SubSelect query plan object. &quot;&lt;$query&quot;&gt; is a RDF:Query object representing a SELECT query.</dd> 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;query&quot;</dt> 
<dd>Returns the sub-select query object.</dd> 
<dt>&quot;plan&quot;</dt> 
<dd>Returns the sub-select query plan object.</dd> 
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
