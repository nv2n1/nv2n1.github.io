---
title: "Attean::TripleModel(3)"
name: "attean-triplemodel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-triplemodel/"
description: "Attean::TripleModel – RDF model backed by a set of triple-stores"
---

<p>Attean::TripleModel – RDF model backed by a set of triple-stores</p> <h2>VERSION</h2>
<p>This document describes Attean::TripleModel version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $model = Attean::TripleModel-&gt;new( stores =&gt; {
    'http://example.org/graph1' =&gt; $store1,
    'http://example.org/graph2' =&gt; $store2,
  } );</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::TripleModel class represents a model that is backed by a set of Attean::API::TripleStore objects, identified by an IRI string. It conforms to the Attean::API::Model role.</p>
<p>The Attean::TripleModel constructor requires one named argument:</p>
<dl> 
<dt>stores</dt> 
<dd>A hash mapping graph IRI values to Attean::API::TripleStore objects representing the backing triple-store for that graph.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;size&quot;</dt> 
 
<dt>&quot;count_quads&quot;</dt> 
 
<dt>&quot;count_quads_estimate&quot;</dt> 
 
<dt>&quot;holds&quot;</dt> 
 
<dt>&quot;get_graphs&quot;</dt> 
 
<dt>&quot;get_quads ( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator for quads in the model that match the supplied $subject, $predicate, $object, and $graph. Any of these terms may be undefined or a Attean::API::Variable object, in which case that term will be considered as a wildcard for the purposes of matching. <p>The returned iterator conforms to both Attean::API::Iterator and Attean::API::QuadIterator.</p> </dd> 
<dt>&quot;plans_for_algebra( $algebra, $planner, $active_graphs, $default_graphs )&quot;</dt> 
<dd>Delegates to an underlying store if the active graph is bound to the store, and the store consumes Attean::API::CostPlanner.</dd> 
<dt>cost_for_plan( $plan )</dt> 
<dd>Attempts to delegate to all the underlying stores if that store consumes Attean::API::CostPlanner.</dd> 
<dt>&quot;add_store( $graph =&gt; $store )&quot;</dt> 
<dd>Add the Attean::TripleStore $store object to the model using the IRI string value $graph as the graph name.</dd> 
<dt>create_graph( $graph )</dt> 
<dd>Create a new Attean::TripleStore and add it to the model using the Attean::API::IRI $graph as the graph name. <p>The store is constructed by using this object's &quot;store_constructor&quot; attribute:</p>  <pre>  my $store = $self-&gt;store_constructor-&gt;($graph);
    </pre> </dd> 
<dt>drop_graph( $graph )</dt> 
<dd>Removes the store associated with the given $graph.</dd> 
<dt>&quot;add_quad ( $quad )&quot;</dt> 
<dd>Adds the specified $quad to the underlying model.</dd> 
<dt>&quot;remove_quad ( $quad )&quot;</dt> 
<dd>Removes the specified $quad from the underlying store.</dd> 
<dt>drop_graph( $graph )</dt> 
<dd>Removes the store associated with the given $graph.</dd> 
<dt>clear_graph( $graph )</dt> 
<dd>Removes all quads with the given $graph.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
