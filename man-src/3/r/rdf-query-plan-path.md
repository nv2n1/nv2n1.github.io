---
title: "RDF::Query::Plan::Path(3)"
name: "rdf-query-plan-path"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-path/"
description: "RDF::Query::Plan::Path – Executable query plan for Paths."
---

<p>RDF::Query::Plan::Path – Executable query plan for Paths.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Path version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( $path_operator, $path, $start, $end, $graph, $distinct, %args )&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;path_operator&quot;</dt> 
<dd>Returns the path operation.</dd> 
<dt>&quot;path&quot;</dt> 
<dd>Returns the path expression.</dd> 
<dt>&quot;start&quot;</dt> 
<dd>Returns the path start node.</dd> 
<dt>&quot;end&quot;</dt> 
<dd>Returns the path end node.</dd> 
<dt>&quot;graph&quot;</dt> 
<dd>Returns the named graph.</dd> 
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
<dd>Returns a string serialization of the plan appropriate for display on the command line.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
