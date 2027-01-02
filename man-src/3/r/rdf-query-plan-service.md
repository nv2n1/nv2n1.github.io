---
title: "RDF::Query::Plan::Service(3)"
name: "rdf-query-plan-service"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan-service/"
description: "RDF::Query::Plan::Service – Executable query plan for remote SPARQL queries."
---

<p>RDF::Query::Plan::Service – Executable query plan for remote SPARQL queries.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan::Service version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Plan class.</p>
<dl> 
<dt>&quot;new ( $endpoint, $plan, $silent, $sparql, [ \%logging_keys ] )&quot;</dt> 
<dd>Returns a new SERVICE (remote endpoint call) query plan object. &quot;&lt;$endpoint&quot;&gt; is the URL of the endpoint (as a node object). &quot;&lt;$plan&quot;&gt; is the query plan representing the query to be sent to the remote endpoint (needed for cost estimates). &quot;&lt;$sparql&quot;&gt; is the serialized SPARQL query to be sent to the remote endpoint. Finally, if present, &quot;&lt;%logging_keys&quot;&gt; is a HASH containing the keys to use in logging the execution of this plan. Valid HASH keys are:  <pre> * bf - The bound/free string representing C&lt;&lt;$plan&gt;&gt;
    </pre> </dd> 
<dt>&quot;new_from_plan ( $endpoint, $plan, $context )&quot;</dt> 
<dd>Returns a new SERVICE query plan object. &quot;&lt;$endpoint&quot;&gt; is the URL of the endpoint (as a string). &quot;&lt;$plan&quot;&gt; is the query plan representing the query to be sent to the remote endpoint. The exact SPARQL serialization that will be used is obtained by getting the originating RDF::Query::Algebra object from &quot;&lt;$plan&quot;&gt;, and serializing it (with the aid of the RDF::Query::ExecutionContext object &quot;&lt;$context&quot;&gt;).</dd> 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;endpoint&quot;</dt> 
 
<dt>&quot;sparql&quot;</dt> 
<dd>Returns the SPARQL query (as a string) that will be sent to the remote endpoint.</dd> 
<dt>&quot;lhs&quot;</dt> 
 
<dt>&quot;silent&quot;</dt> 
<dd>Returns a boolean value indicating whether the service plan will ignore errors.</dd> 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the query plan that will be used in the remote service call.</dd> 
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
 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the query plan appropriate for display on the command line.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
