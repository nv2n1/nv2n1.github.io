---
title: "RDF::Trine::Model(3)"
name: "rdf-trine-model"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-model/"
description: "RDF::Trine::Model – Model class"
---

<p>RDF::Trine::Model – Model class</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Model version 1.019</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $store )&quot;</dt> 
<dd>Returns a new model over the supplied rdf store or a new temporary model. If you provide an unblessed value, it will be used to create a new rdf store.</dd> 
<dt>&quot;temporary_model&quot;</dt> 
<dd>Returns a new temporary (non-persistent) model.</dd> 
<dt>&quot;dataset_model ( default =&gt; \@dgraphs, named =&gt; \@ngraphs )&quot;</dt> 
<dd>Returns a new model object with the default graph mapped to the union of the graphs named in @dgraphs, and with available named graphs named in @ngraphs.</dd> 
<dt>&quot;begin_bulk_ops&quot;</dt> 
<dd>Provides a hint to the backend that many update operations are about to occur. The backend may use this hint to, for example, aggregate many operations into a single operation, or delay index maintenence. After the update operations have been executed, &quot;end_bulk_ops&quot; should be called to ensure the updates are committed to the backend.</dd> 
<dt>&quot;end_bulk_ops&quot;</dt> 
<dd>Provides a hint to the backend that a set of bulk operations have been completed and may be committed to the backend.</dd> 
<dt>&quot;logger ( [ $logger ] )&quot;</dt> 
<dd>Returns the logging object responsible for recording data inserts and deletes. <p>If $logger is passed as an argument, sets the logger to this object.</p> </dd> 
<dt>&quot;add_statement ( $statement [, $context] )&quot;</dt> 
<dd>Adds the specified $statement to the rdf store.</dd> 
<dt>&quot;add_hashref ( $hashref [, $context] )&quot;</dt> 
<dd>Add triples represented in an RDF/JSON-like manner to the model. <p>See &quot;as_hashref&quot; for full documentation of the hashref format.</p> </dd> 
<dt>&quot;add_iterator ( $iter )&quot;</dt> 
<dd>Add triples from the statement iterator to the model.</dd> 
<dt>&quot;add_list ( @elements )&quot;</dt> 
<dd>Adds an rdf:List to the model with the given elements. Returns the node object that is the head of the list.</dd> 
<dt>&quot;get_list ( $head )&quot;</dt> 
<dd>Returns a list of nodes that are elements of the rdf:List represented by the supplied head node.</dd> 
<dt>&quot;remove_list ( $head [, orphan_check =&gt; 1] )&quot;</dt> 
<dd>Removes the nodes of type rdf:List that make up the list. Optionally checks each node before removal to make sure that it is not used in any other statements. Returns false if the list was removed completely; returns the first remaining node if the removal was abandoned because of an orphan check.</dd> 
<dt>&quot;get_sequence ( $seq )&quot;</dt> 
<dd>Returns a list of nodes that are elements of the rdf:Seq sequence.</dd> 
<dt>&quot;remove_statement ( $statement [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the rdf store.</dd> 
<dt>&quot;remove_statements ( $subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Removes all statements matching the supplied $statement pattern from the rdf store.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of statements in the model.</dd> 
<dt>&quot;etag&quot;</dt> 
<dd>If the model is based on a store that has the capability and knowledge to support caching, this method returns a persistent token that will remain consistent as long as the store's data doesn't change. This token is acceptable for use as an HTTP ETag.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the underlying store, false otherwise. If $feature is not specified, returns a list of supported features.</dd> 
<dt>&quot;count_statements ( $subject, $predicate, $object )&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_statements ($subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns an iterator of all statements matching the specified subject, predicate and objects from the rdf store. Any of the arguments may be undef to match any value. <p>If three or fewer arguments are given, the statements returned will be matched based on triple semantics (the graph union of triples from all the named graphs). If four arguments are given (even if $context is undef), statements will be matched based on quad semantics (the union of all quads in the underlying store).</p> </dd> 
<dt>&quot;get_pattern ( $bgp [, $context] [, %args ] )&quot;</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern. <p>If $context is given, restricts BGP matching to only quads with the $context value.</p> <p>%args may contain an 'orderby' key-value pair to request a specific ordering based on variable name. The value for the 'orderby' key should be an ARRAY reference containing variable name and direction ('ASC' or 'DESC') tuples. A valid %args hash, therefore, might look like &quot;orderby =&gt; [qw(name ASC)]&quot; (corresponding to a SPARQL-like request to 'ORDER BY ASC(?name)').</p> </dd> 
<dt>&quot;get_sparql ( $sparql )&quot;</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern.</dd> 
<dt>&quot;get_graphs&quot;</dt> 
 
<dt>&quot;get_contexts&quot;</dt> 
<dd>Returns an iterator containing the nodes representing the named graphs in the model.</dd> 
<dt>&quot;as_stream&quot;</dt> 
<dd>Returns an iterator containing every statement in the model.</dd> 
<dt>&quot;as_hashref&quot;</dt> 
<dd>Returns a hashref representing the model in an RDF/JSON-like manner. <p>A graph like this (in Turtle):</p>  <pre>  @prefix ex: &lt;http://example.com/&gt; .
  
  ex:subject1
    ex:predicate1
      &quot;Foo&quot;@en ,
      &quot;Bar&quot;^^ex:datatype1 .
  
  _:bnode1
    ex:predicate2
      ex:object2 ;
    ex:predicate3 ;
      _:bnode3 .
    </pre> <p>Is represented like this as a hashref:</p>  <pre>  {
    &quot;http://example.com/subject1&quot; =&gt; {
      &quot;http://example.com/predicate1&quot; =&gt; [
        { 'type'=&gt;'literal', 'value'=&gt;&quot;Foo&quot;, 'lang'=&gt;&quot;en&quot; },
        { 'type'=&gt;'literal', 'value'=&gt;&quot;Bar&quot;, 'datatype'=&gt;&quot;http://example.com/datatype1&quot; },
      ],
    },
    &quot;_:bnode1&quot; =&gt; {
      &quot;http://example.com/predicate2&quot; =&gt; [
        { 'type'=&gt;'uri', 'value'=&gt;&quot;http://example.com/object2&quot; },
      ],
      &quot;http://example.com/predicate2&quot; =&gt; [
        { 'type'=&gt;'bnode', 'value'=&gt;&quot;_:bnode3&quot; },
      ],
    },
  }
    </pre> <p>Note that the type of subjects (resource or blank node) is indicated entirely by the convention of starting blank nodes with &quot;_:&quot;.</p> <p>This hashref structure is compatible with RDF/JSON and with the ARC2 library for PHP.</p> </dd> 
<dt>&quot;as_graphviz&quot;</dt> 
<dd>Returns a GraphViz object of the RDF graph of this model, ignoring graph names/contexts. <p>This method will attempt to load the GraphViz module at runtime and will fail if the module is unavailable.</p> </dd>
</dl> <h3>Node-Centric Graph API</h3>
<dl> 
<dt>&quot;subjects ( $predicate, $object )&quot;</dt> 
<dd>Returns a list of the nodes that appear as the subject of statements with the specified $predicate and $object. Either of the two arguments may be undef to signify a wildcard.</dd> 
<dt>&quot;predicates ( $subject, $object )&quot;</dt> 
<dd>Returns a list of the nodes that appear as the predicate of statements with the specified $subject and $object. Either of the two arguments may be undef to signify a wildcard.</dd> 
<dt>&quot;objects ( $subject, $predicate [, $graph ] [, %options ] )&quot;</dt> 
<dd>Returns a list of the nodes that appear as the object of statements with the specified $subject and $predicate. Either of the two arguments may be undef to signify a wildcard. You can further filter objects using the %options argument. Keys in %options indicate the restriction type and may be 'type', 'language', or 'datatype'. The value of the 'type' key may be one of 'node', 'nil', 'blank', 'resource', 'literal', or 'variable'. The use of either 'language' or 'datatype' restrict objects to literal nodes with a specific language or datatype value, respectively.</dd> 
<dt>&quot;objects_for_predicate_list ( $subject, @predicates )&quot;</dt> 
<dd>Given the RDF::Trine::Node objects $subject and @predicates, finds all matching triples in the model with the specified subject and any of the given predicates, and returns a list of object values (in the partial order given by the ordering of @predicates).</dd> 
<dt>&quot;bounded_description ( $node )&quot;</dt> 
<dd>Returns an RDF::Trine::Iterator::Graph object over the bounded description triples for $node (all triples resulting from a graph traversal starting with &quot;node&quot; and stopping at non-blank nodes).</dd> 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
