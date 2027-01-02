---
title: "Attean::API::MutableModel(3)"
name: "attean-api-mutablemodel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-mutablemodel/"
description: "Attean::API::MutableModel – Role representing mutable models"
---

<p>Attean::API::MutableModel – Role representing mutable models</p> <h2>VERSION</h2>
<p>This document describes Attean::API::MutableModel version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role that mutable models consume. It defines the required methods for updating data, and provides default functionality.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Model role.</p> <h2>REQUIRED METHODS</h2>
<p>Classes consuming this role must provide the following methods:</p>
<dl> 
<dt>add_quad( $quad )</dt> 
<dd>Adds the Attean::API::Quad $quad to the model.</dd> 
<dt>remove_quad( $quad )</dt> 
<dd>Removes the Attean::API::Quad $quad from the model.</dd> 
<dt>create_graph( $graph )</dt> 
<dd>Creates a new, empty graph in the model with the Attean::API::BlankOrIRI identifier $graph. If the model does not support empty graphs, this operation may be a no-op.</dd> 
<dt>drop_graph( $graph )</dt> 
<dd>Removes the graph in the model with the Attean::API::BlankOrIRI identifier $graph.</dd> 
<dt>clear_graph( $graph )</dt> 
<dd>Removes all quads that belong to the graph in the model with the Attean::API::BlankOrIRI identifier $graph. If the model does not support empty graphs, this operation may be an alias for drop_graph( $graph ).</dd>
</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;load_triples( $format, $graph =&gt; $data )&quot;</dt> 
<dd>Parses the serialized triples contained in the string $data using the $format parser (see &quot;get_parser&quot; in Attean). Triples resulting from parsing are turned into quads using the $graph identifier, and added to the model.</dd> 
<dt>&quot;load_triples_from_io( $format, $graph =&gt; $data )&quot;</dt> 
<dd>Parses the serialized triples read from the filehandle $io using the $format parser (see &quot;get_parser&quot; in Attean). Triples resulting from parsing are turned into quads using the $graph identifier, and added to the model.</dd> 
<dt>add_iter( $iter )</dt> 
<dd>Adds all the quads from the Attean::API::QuadIterator $iter to the model.</dd> 
<dt>&quot;add_list( $graph, @elements )&quot;</dt> 
<dd>Adds an rdf:List encoded list of @elements to the model in the $graph. Returns the Attean::API::Blank head of the list.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
