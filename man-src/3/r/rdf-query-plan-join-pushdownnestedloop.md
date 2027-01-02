---
title: "RDF::Query::Plan::Join::PushDownNestedLoop(3)"
name: "rdf-query-plan-join-pushdownnestedloop"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-join-pushdownnestedloop/"
description: "RDF::Query::Plan::Join::PushDownNestedLoop – Executable query plan for nested loop joins."
---

<p>RDF::Query::Plan::Join::PushDownNestedLoop – Executable query plan for nested loop joins.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Join::PushDownNestedLoop version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan::Join class.</p>
<dl> 
<dt>&quot;new ( $lhs, $rhs, $opt )&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;plan_node_name&quot;</dt> 
<dd>Returns the string name of this plan node, suitable for use in serialization.</dd> 
<dt>&quot;graph ( $g )&quot;</dt> 
 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the plan appropriate for display on the command line.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
