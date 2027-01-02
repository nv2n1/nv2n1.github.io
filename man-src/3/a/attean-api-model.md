---
title: "Attean::API::Model(3)"
name: "attean-api-model"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-model/"
description: "Attean::API::Model – RDF Model"
---

<p>Attean::API::Model – RDF Model</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Model version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::Model role defines a common API for all RDF models to conform to. It is provides a consistent interface for probing, counting, and retrieving Attean::API::Quads matching a pattern, as well as related functionality such as enumerating the graph names, and extracting structured data from the models' quads.</p> <h2>REQUIRED METHODS</h2>
<p>The following methods are required by the Attean::API::Model role:</p>
<dl> 
<dt>&quot;get_quads( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator for quads in the model that match the supplied $subject, $predicate, $object, and $graph. <p>Any of these terms may be:</p> <p>* An Attean::API::Term object, in which case matching is equality-based</p> <p>* A Attean::API::Variable object or &quot;undef&quot;, in which case that term will be considered as a wildcard for the purposes of matching</p> <p>* An ARRAY reference of Attean::API::Term objects, in which case the matching will be equality-based on the disjunction of the supplied terms</p> <p>The returned iterator conforms to both Attean::API::Iterator and Attean::API::QuadIterator.</p> </dd> 
<dt>&quot;count_quads( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns the number of quads in the model matching the supplied pattern (using the same matching semantics as &quot;get_quads&quot;).</dd> 
<dt>&quot;count_quads_estimate( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns an estimate of the number of quads in the model matching the supplied pattern (using the same matching semantics as &quot;get_quads&quot;). This estimate is guaranteed to non-zero if the count returned from an equivalent call to `count_quads` would return a non-zero result.</dd> 
<dt>&quot;get_graphs&quot;</dt> 
<dd>Returns an Attean::API::Iterator of distinct Attean::API::Term objects that are used in the graph position of quads in the model.</dd>
</dl> <h2>METHODS</h2>
<p>The Attean::API::Model role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;get_bindings( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Result objects corresponding to quads in the model matching the supplied pattern. For each Attean::API::Variable in the pattern list, a mapping will be present in the corresponding result object. For example, &quot;$model-&gt;get_bindings( variable('s') )&quot; will return an iterator of results containing just a mapping from 's' to subjects of all quads in the model.</dd> 
<dt>&quot;get_list( $graph, $head )&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Term objects that are members of the rdf:List with the specified $head (and matching restricted to only the specified $graph). <p>To check if a certain term is a list, the &quot;holds&quot; method may be used, for example:</p>  <pre>  $model-&gt;holds($head, iri('http://www.w3.org/1999/02/22-rdf-syntax-ns#first'), undef, $graph))
    </pre> <p>will return true if a given term $head is a list.</p> </dd> 
<dt>&quot;get_sequence( $graph, $head )&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Term objects that are members of the rdf:Sequence with the specified $head (and matching restricted to only the specified $graph).</dd> 
<dt>&quot;subjects( $predicate, $object, $graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Term objects of all subjects of quads matching the supplied pattern (using the same matching semantics as &quot;get_quads&quot;). <p>The objects returned will not necessarily be unique. It will instead be equivalent to calling &quot;get_quads&quot; and accessing &quot;$quad-&gt;subject&quot; for each $quad value returned by the iterator. For an iterator of unique subjects, use &quot;$model-&gt;subjects-&gt;uniq&quot;.</p> </dd> 
<dt>&quot;predicates( $subject, $object, $graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Term objects of all predicates of quads matching the supplied pattern (using the same matching semantics as &quot;get_quads&quot; with an &quot;undef&quot; predicate). <p>The objects returned will not necessarily be unique (see the note for &quot;subjects&quot; above).</p> </dd> 
<dt>&quot;objects( $subject, $predicate, $graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Term objects of all objects of quads matching the supplied pattern (using the same matching semantics as &quot;get_quads&quot; with an &quot;undef&quot; object). <p>The objects returned will not necessarily be unique (see the note for &quot;subjects&quot; above).</p> </dd> 
<dt>&quot;graphs( $subject, $predicate, $object )&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Term objects of all graphs of quads matching the supplied pattern (using the same matching semantics as &quot;get_quads&quot; with an &quot;undef&quot; graph). <p>The objects returned will not necessarily be unique (see the note for &quot;subjects&quot; above).</p> </dd> 
<dt>graph_nodes( $graph )</dt> 
<dd>Returns an Attean::API::Iterator of Attean::API::Term objects of unique subjects and objects present in the specified $graph.</dd> 
<dt>&quot;holds($s, $p, $o, $g)&quot;</dt> 
 
<dt>holds($triple_pattern)</dt> 
 
<dt>holds($quad_pattern)</dt> 
<dd>Returns true if the triple/quad pattern matches any data in the model, false otherwise.</dd> 
<dt>&quot;algebra_holds($algebra, $graph)&quot;</dt> 
 
<dt>&quot;algebra_holds($algebra, \@graphs)&quot;</dt> 
<dd>Returns true if the algebra, evaluated with the supplied default graph(s) matches any data in the model, false otherwise. This is equivalent to the result of an ASK query over the supplied algebra.</dd> 
<dt>&quot;evaluate($algebra, [ $default_graph | \@default_graphs ])&quot;</dt> 
<dd>Returns an Attean::API::Iterator of Attean::Result objects which result from evaluating the given query algebra (e.g. one obtained from parsing a query with AtteanX::Parser::SPARQL) with the supplied default graph(s) against data in the model.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
