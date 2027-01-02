---
title: "RDF::Query::Plan::Aggregate(3)"
name: "rdf-query-plan-aggregate"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-aggregate/"
description: "RDF::Query::Plan::Aggregate – Executable query plan for Aggregates."
---

<p>RDF::Query::Plan::Aggregate – Executable query plan for Aggregates.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Aggregate version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( $pattern, \@group_by, expressions =&gt; [ [ $alias, $op, \%options, @attributes ], ... ] )&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the query plan that will be used to produce the aggregated data.</dd> 
<dt>&quot;groupby&quot;</dt> 
<dd>Returns the grouping arguments that will be used to produce the aggregated data.</dd> 
<dt>&quot;plan_node_name&quot;</dt> 
<dd>Returns the string name of this plan node, suitable for use in serialization.</dd> 
<dt>&quot;plan_node_data&quot;</dt> 
<dd>Returns the data for this plan node that corresponds to the values described by the signature returned by &quot;plan_prototype&quot;.</dd> 
<dt>&quot;sse ( $context, $indent )&quot;</dt> 
 
<dt>&quot;distinct&quot;</dt> 
<dd>Returns true if the pattern is guaranteed to return distinct results.</dd> 
<dt>&quot;ordered&quot;</dt> 
<dd>Returns true if the pattern is guaranteed to return ordered results.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
