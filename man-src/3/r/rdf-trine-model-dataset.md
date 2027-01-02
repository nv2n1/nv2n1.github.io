---
title: "RDF::Trine::Model::Dataset(3)"
name: "rdf-trine-model-dataset"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-model-dataset/"
description: "RDF::Trine::Model::Dataset – Model for SPARQL datasets"
---

<p>RDF::Trine::Model::Dataset – Model for SPARQL datasets</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Model::Dataset version 1.019</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered unstable. In the future, this module may change in backwards-incompatible ways, or be removed entirely. If you need functionality that this module provides, please get in touch &lt;http://www.perlrdf.org/&gt;.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Model class.</p>
<dl> 
<dt>&quot;new ( $model )&quot;</dt> 
<dd>Returns a new dataset-model over the supplied model.</dd> 
<dt>&quot;push_dataset ( default =&gt; \@graphs, named =&gt; \@graphs )&quot;</dt> 
<dd>Creates a new dataset view over the underlying model.</dd> 
<dt>&quot;pop_dataset&quot;</dt> 
<dd>Removes the last pushed dataset view.</dd> 
<dt>&quot;temporary_model&quot;</dt> 
<dd>Returns a new temporary (non-persistent) model.</dd> 
<dt>&quot;add_hashref ( $hashref [, $context] )&quot;</dt> 
<dd>Add triples represented in an RDF/JSON-like manner to the model.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of statements in the model.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the underlying store, false otherwise. If $feature is not specified, returns a list of supported features.</dd> 
<dt>&quot;count_statements ( $subject, $predicate, $object )&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;add_statement ( $statement [, $context] )&quot;</dt> 
<dd>Adds the specified $statement to the rdf store.</dd> 
<dt>&quot;remove_statement ( $statement [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the rdf store.</dd> 
<dt>&quot;remove_statements ( $subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Removes all statements matching the supplied $statement pattern from the rdf store.</dd> 
<dt>&quot;get_statements ($subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns an iterator of all statements matching the specified subject, predicate and objects from the rdf store. Any of the arguments may be undef to match any value. <p>If three or fewer arguments are given, the statements returned will be matched based on triple semantics (the graph union of triples from all the named graphs). If four arguments are given (even if $context is undef), statements will be matched based on quad semantics (the union of all quads in the underlying store).</p> </dd> 
<dt>&quot;get_pattern ( $bgp [, $context] [, %args ] )&quot;</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern.</dd> 
<dt>&quot;get_sparql ( $sparql )&quot;</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern.</dd> 
<dt>&quot;get_graphs&quot;</dt> 
 
<dt>&quot;get_contexts&quot;</dt> 
<dd>Returns an iterator containing the nodes representing the named graphs in the model.</dd> 
<dt>&quot;model&quot;</dt> 
<dd>Returns the underlying model object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
