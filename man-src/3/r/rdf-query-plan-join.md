---
title: "RDF::Query::Plan::Join(3)"
name: "rdf-query-plan-join"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-join/"
description: "RDF::Query::Plan::Join – Join query plan base class."
---

<p>RDF::Query::Plan::Join – Join query plan base class.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Join version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( $lhs, $rhs, $optional )&quot;</dt> 
 
<dt>&quot;lhs&quot;</dt> 
<dd>Returns the left-hand-side plan to the join.</dd> 
<dt>&quot;rhs&quot;</dt> 
<dd>Returns the right-hand-side plan to the join.</dd> 
<dt>&quot;optional&quot;</dt> 
 
<dt>&quot;bf ()&quot;</dt> 
<dd>Returns a string representing the state of the nodes of the triple (bound or free).</dd> 
<dt>&quot;join_classes&quot;</dt> 
<dd>Returns the class names of all available join algorithms.</dd> 
<dt>&quot;distinct&quot;</dt> 
<dd>Returns true if the pattern is guaranteed to return distinct results.</dd> 
<dt>&quot;ordered&quot;</dt> 
<dd>Returns true if the pattern is guaranteed to return ordered results.</dd> 
<dt>&quot;plan_prototype&quot;</dt> 
<dd>Returns a list of scalar identifiers for the type of the content (children) nodes of this plan node. See RDF::Query::Plan for a list of the allowable identifiers.</dd> 
<dt>&quot;plan_node_data&quot;</dt> 
<dd>Returns the data for this plan node that corresponds to the values described by the signature returned by &quot;plan_prototype&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
