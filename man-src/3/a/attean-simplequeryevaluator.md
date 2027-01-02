---
title: "Attean::SimpleQueryEvaluator(3)"
name: "attean-simplequeryevaluator"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-simplequeryevaluator/"
description: "Attean::SimpleQueryEvaluator – Simple query evaluator"
---

<p>Attean::SimpleQueryEvaluator – Simple query evaluator</p> <h2>VERSION</h2>
<p>This document describes Attean::SimpleQueryEvaluator version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $algebra = Attean-&gt;get_parser('SPARQL')-&gt;parse('SELECT * WHERE { ... }');
  my $active_graph = Attean::IRI-&gt;new('http://example.org/');
  my $e = Attean::SimpleQueryEvaluator-&gt;new( model =&gt; $model );
  my $iter = $e-&gt;evaluate( $algebra, $active_graph );</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::SimpleQueryEvaluator class implements a simple query evaluator that, given an Attean::API::Algebra and a Attean::API::Model object, evaluates the query represented by the algebra using data from the model, and returns a query result.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;model&quot;</dt> 
<dd>The Attean::API::Model object used for query evaluation.</dd> 
<dt>&quot;default_graph&quot;</dt> 
<dd>The Attean::API::IRI object representing the default graph in the &quot;model&quot;. The default graph will be excluded from enumeration of graph names for query features such as &quot;GRAPH ?g {}&quot;.</dd> 
<dt>&quot;request_signer&quot;</dt> 
<dd>If set, used to modify HTTP::Request objects used in evaluating SERVICE calls before the request is made. This may be used to, for example, add cryptographic signature headers to the request. The modification is performed by calling &quot;$request_signer-&gt;sign( $request )&quot;.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;evaluate( $algebra, $active_graph )&quot;</dt> 
<dd>Returns an Attean::API::Iterator object with results produced by evaluating the query $algebra against the evaluator's &quot;model&quot;, using the supplied $active_graph.</dd> 
<dt>&quot;evaluate_pattern( $pattern, $active_graph, \@new_vars, \%blanks )&quot;</dt> 
<dd>Returns an Attean::API::Iterator object with results produced by evaluating the triple- or quad-pattern $pattern against the evaluator's &quot;model&quot;, using the supplied $active_graph. <p>If the &quot;ground_blanks&quot; option is false, replaces blank nodes in the pattern with fresh variables before evaluation, and populates %blanks with pairs ($variable_name =&gt; $variable_node). Each new variable is also appended to @new_vars as it is created.</p> </dd> 
<dt>&quot;new_service_client( $endpoint, $silent )&quot;</dt> 
<dd>Returns a new Attean::SPARQLClient for use in evaluating queries using the SPARQL Protocol against the given endpoint.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
