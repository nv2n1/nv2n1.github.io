---
title: "RDF::Query::ServiceDescription(3)"
name: "rdf-query-servicedescription"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-servicedescription/"
description: "RDF::Query::ServiceDescription – Class for describing federated query data sources."
---

<p>RDF::Query::ServiceDescription – Class for describing federated query data sources.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::ServiceDescription version 2.919.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $service_uri, %data )&quot;</dt> 
 
<dt>&quot;new_from_uri ( $url )&quot;</dt> 
<dd>Creates a new service description object using the DARQ-style service description data located at $url.</dd> 
<dt>&quot;new_with_model ( $model )&quot;</dt> 
<dd>Creates a new service description object using the DARQ-style service description data loaded in the supplied $model object.</dd> 
<dt>&quot;url&quot;</dt> 
<dd>Returns the endpoint URL of the service.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of triples the service claims to have.</dd> 
<dt>&quot;label&quot;</dt> 
<dd>Returns the label of the service.</dd> 
<dt>&quot;definitive&quot;</dt> 
<dd>Returns true if the endpoint claims to have definitive information.</dd> 
<dt>&quot;capabilities&quot;</dt> 
<dd>Returns an ARRAY reference of capabilities (as HASH references) of the service. Each capability will contain information on size, selectivity, any subject-object filter, and required predicate, with the following classes:  <pre>  $capability-&gt;{object_selectivity} # RDF::Trine::Node::Literal xsd:double
  $capability-&gt;{sofilter} # RDF::Query::Expression
  $capability-&gt;{size} # RDF::Trine::Node::Literal xsd:integer
  $capability-&gt;{pred} # RDF::Trine::Node::Resource
    </pre> </dd> 
<dt>&quot;patterns&quot;</dt> 
<dd>Returns an ARRAY reference of RDF::Query::Algebra::BasicGraphPattern objects representing common patterns used by the endpoint.</dd> 
<dt>&quot;computed_statement_generator&quot;</dt> 
<dd>Returns a closure appropriate for passing to &quot;RDF::Query-&gt;add_computed_statement_generator&quot; to generate statement iterators for the remote service. <p>This closure takes &quot;($query, $bridge, \%bound, $subj, $pred, $obj [, $context ] )&quot; as arguments and returns either &quot;undef&quot; if no statements can be generated given the arguments, or a &quot;RDF::Trine::Iterator::Graph&quot; iterator containing statements matching &quot;$subj, $pred, $obj [, $context ]&quot;.</p> </dd> 
<dt>&quot;answers_triple_pattern ( $triple )&quot;</dt> 
<dd>Returns true if the service described by this object can answer queries comprised of the supplied triple pattern.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
