---
title: "Attean(3)"
name: "attean"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean/"
description: "Attean – A Semantic Web Framework"
---

<p>Attean – A Semantic Web Framework</p> <h2>VERSION</h2>
<p>This document describes Attean version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use Attean;
  use Attean::RDF qw(iri);
  
  my $store = Attean-&gt;get_store('Memory')-&gt;new();
  my $parser = Attean-&gt;get_parser('NTriples')-&gt;new();
  
  # iterator of triples and quads
  my $iter = $parser-&gt;parse_iter_from_io(\*STDIN);
  
  # add a graph name to all triples
  my $graph = iri('http://graph-name/');
  my $quads = $iter-&gt;as_quads($graph);
  
  $store-&gt;add_iter($quads);
  my $model = Attean::QuadModel-&gt;new( store =&gt; $store );
  my $iter = $model-&gt;get_quads();
  while (my $quad = $iter-&gt;next) {
    say $quad-&gt;object-&gt;ntriples_string;
  }
  # run a SPARQL query and iterate over the results
  my $sparql = 'SELECT * WHERE { ?s ?p ?o }';
  my $s = Attean-&gt;get_parser('SPARQL')-&gt;new();
  my ($algebra) = $s-&gt;parse($sparql);
  my $results = $model-&gt;evaluate($algebra, $graph);
  while (my $r = $results-&gt;next) {
    say $r-&gt;as_string;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Attean provides APIs for parsing, storing, querying, and serializing Semantic Web (RDF and SPARQL) data.</p> <h2>METHODS</h2>
<dl> 
<dt>get_store( $NAME )</dt> 
<dd>Attempts to find a Attean::API::Store implementation with the given $NAME. This is done using Module::Pluggable and will generally be searching for class names &quot;AtteanX::Store::$NAME&quot;. <p>Returns the full class name if a matching implementation is found, otherwise returns undef.</p> </dd> 
<dt>&quot;temporary_model&quot;</dt> 
<dd>Returns a temporary, mutable quad model based on a AtteanX::Store::Memory store.</dd> 
<dt>get_serializer( $NAME )</dt> 
 
<dt>&quot;get_serializer( filename =&gt; $FILENAME )&quot;</dt> 
 
<dt>&quot;get_serializer( media_type =&gt; $MEDIA_TYPE )&quot;</dt> 
<dd>Attempts to find a Attean::API::Serializer serializer class with the given $NAME, or that can serialize files with the $MEDIA_TYPE media type. <p>Returns the full class name if a matching implementation is found, otherwise returns undef.</p> </dd> 
<dt>get_parser( $NAME )</dt> 
 
<dt>&quot;get_parser( filename =&gt; $FILENAME )&quot;</dt> 
 
<dt>&quot;get_parser( media_type =&gt; $MEDIA_TYPE )&quot;</dt> 
<dd>Attempts to find a Attean::API::Parser parser class with the given $NAME, or that can parse files with the same extension as $FILENAME, or that can parse files with the $MEDIA_TYPE media type. <p>Returns the full class name if a matching implementation is found, otherwise returns undef.</p> </dd> 
<dt>&quot;negotiate_serializer ( request_headers =&gt; $request_headers, restrict =&gt; \@serializer_names, extend =&gt; \%media_types )&quot;</dt> 
<dd>Returns a two-element list containing an appropriate media type and Attean::API::Serializer class as decided by HTTP::Negotiate. If the 'request_headers' key-value is supplied, the $request_headers is passed to &quot;HTTP::Negotiate::choose&quot;. The option 'restrict', set to a list of serializer names, can be used to limit the serializers to choose from. Finally, an &quot;&lt;'extend'&quot;&gt; option can be set to a hashref that contains MIME-types as keys and a custom variant as value. This will enable the user to use this negotiator to return a type that isn't supported by any serializers. The subsequent code will have to find out how to return a representation.</dd> 
<dt>&quot;acceptable_parsers ( handles =&gt; $item_role, prefer =&gt; $parser_role )&quot;</dt> 
<dd>Returns a string value expressing the media types that are acceptable to the parsers available to the system. This string may be used as an 'Accept' HTTP header value. <p>If a &quot;handles&quot; role is supplied, only parsers that produce objects that conform to $item_role will be included.</p> <p>If a &quot;prefer&quot; role is supplied, only parsers that conform to $parser_role will be included.</p> <p>Parsers are given a quality-value (expressing a preferred order or use) based on the roles each parser consumes. Parsers consuming Attean::API::PullParser are preferred, while those consuming Attean::API::AtOnceParser are not preferred. An exact ordering between parsers consuming similar roles is currently undefined.</p> </dd> 
<dt>register_global_function( %uri_to_func )</dt> 
 
<dt>get_global_function( $uri )</dt> 
 
<dt>register_global_functional_form( %uri_to_func )</dt> 
 
<dt>get_global_functional_form( $uri )</dt> 
 
<dt>register_global_aggregate( %uri_to_hash )</dt> 
 
<dt>get_global_aggregate( $uri )</dt> 
 
<dt>register_datatype_role( %uri_to_role )</dt> 
 
<dt>get_datatype_role( $uri )</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
