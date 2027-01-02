---
title: "RDF::Query(3)"
name: "rdf-query"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query/"
description: "RDF::Query – A complete SPARQL 1.1 Query and Update implementation for use with RDF::Trine."
---

<p>RDF::Query – A complete SPARQL 1.1 Query and Update implementation for use with RDF::Trine.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query version 2.919.</p> <h2>SYNOPSIS</h2>
<pre><code> # SPARQL SELECT Query
 my $query = RDF::Query-&gt;new( 'SELECT * WHERE ...' );
 my $iterator = $query-&gt;execute( $model );
 while (my $row = $iterator-&gt;next) {
   # $row is a HASHref containing variable name -&gt; RDF Term bindings
   print $row-&gt;{ 'var' }-&gt;as_string;
 }
 
 # SPARQL CONSTRUCT/DESCRIBE Query
 my $query = RDF::Query-&gt;new( 'CONSTRUCT { ... } WHERE ...' );
 my $iterator = $query-&gt;execute( $model );
 while (my $st = $iterator-&gt;next) {
   # $st is a RDF::Trine::Statement object representing an RDF triple
   print $st-&gt;as_string;
 }
 
 # SPARQL ASK Query
 my $query = RDF::Query-&gt;new( 'ASK WHERE ...' );
 my $iterator = $query-&gt;execute( $model );
 my $bool = $iterator-&gt;get_boolean;
 if ($bool) {
   print "Yes!\n";
 }
 
 # RDQL Query
 my $query = new RDF::Query ( $rdql, { lang =&gt; 'rdql' } );
 my @rows = $query-&gt;execute( $model ); # in list context, returns all results</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Query allows SPARQL and RDQL queries to be run against an RDF model, returning rows of matching results.</p>
<p>See &lt;http://www.w3.org/TR/rdf-sparql-query/&gt; for more information on SPARQL.</p>
<p>See &lt;http://www.w3.org/Submission/2004/SUBM-RDQL-20040109/&gt; for more information on RDQL.</p> <h2>CHANGES IN VERSION 2.900</h2>
<p>The 2.9xx versions of RDF::Query introduce some significant changes that will lead to a stable 3.000 release supporting SPARQL 1.1. Version 2.902 introduces the SPARQL 1.1 features up to date with the SPARQL 1.1 working drafts as of its release date. Version 2.902 also is the first version to require use of RDF::Trine for the underlying RDF store. This change means that RDF::Core is no longer supported, and while Redland is still supported, its handling of &quot;contexts&quot; (named graphs) means that existing RDF triples stored in Redland without associated contexts will not be accessible from RDF::Query. See RDF::Trine::Store for more information on supported backend stores.</p> <h2>CHANGES IN VERSION 2.000</h2>
<p>There are many changes in the code between the 1.x and 2.x releases. Most of these changes will only affect queries that should have raised errors in the first place (SPARQL parsing, queries that use undefined namespaces, etc.). Beyond these changes, however, there are some significant API changes that will affect all users:</p>
<dl> 
<dt>Use of RDF::Trine objects</dt> 
<dd>All nodes and statements returned by RDF::Query are now RDF::Trine objects (more specifically, RDF::Trine::Node and RDF::Trine::Statement objects). This differes from RDF::Query 1.x where nodes and statements were of the same type as the underlying model (Redland nodes from a Redland model and RDF::Core nodes from an RDF::Core model). <p>In the past, it was possible to execute a query and not know what type of nodes were going to be returned, leading to overly verbose code that required examining all nodes and statements with the bridge object. This new API brings consistency to both the execution model and client code, greatly simplifying interaction with query results.</p> </dd> 
<dt>Binding Result Values</dt> 
<dd>Binding result values returned by calling &quot;$iterator-&gt;next&quot; are now HASH references (instead of ARRAY references), keyed by variable name. Where prior code might use this code (modulo model definition and namespace declarations):  <pre>  my $sparql = 'SELECT ?name ?homepage WHERE { [ foaf:name ?name ; foaf:homepage ?homepage ] }';
  my $query = RDF::Query-&gt;new( $sparql );
  my $iterator = $query-&gt;execute( $model );
  while (my $row = $iterator-&gt;()) {
    my ($name, $homepage) = @$row;
    # ...
  }
    </pre> <p>New code using RDF::Query 2.000 and later should instead use:</p>  <pre>  my $sparql = 'SELECT ?name ?homepage WHERE { [ foaf:name ?name ; foaf:homepage ?homepage ] }';
  my $query = RDF::Query-&gt;new( $sparql );
  my $iterator = $query-&gt;execute( $model );
  while (my $row = $iterator-&gt;next) {
    my $name = $row-&gt;{ name };
    my $homepage = $row-&gt;{ homepage };
    # ...
  }
    </pre> <p>(Also notice the new method calling syntax for retrieving rows.)</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $query, \%options )&quot;</dt> 
<dd>Returns a new RDF::Query object for the specified $query. The query language defaults to SPARQL 1.1, but may be set specifically with the appropriate %options value. Valid %options are: <p>* lang</p> <p>Specifies the query language. Acceptable values are 'sparql11', 'sparql', or 'rdql'.</p> <p>* base_uri</p> <p>Specifies the base URI used in parsing the query.</p> <p>* update</p> <p>A boolean value indicating whether update operations are allowed during query execution.</p> <p>* load_data</p> <p>A boolean value indicating whether URIs used in SPARQL FROM and FROM NAMED clauses should be dereferenced and the resulting RDF content used to construct the dataset against which the query is run.</p> </dd> 
<dt>&quot;get ( $model )&quot;</dt> 
<dd>Executes the query using the specified model, and returns the first matching row as a LIST of values.</dd> 
<dt>&quot;prepare ( $model )&quot;</dt> 
<dd>Prepares the query, constructing a query execution plan, and returns a list containing ($plan, $context). To execute the plan, call &quot;execute_plan( $plan, $context )&quot;.</dd> 
<dt>&quot;execute ( $model, %args )&quot;</dt> 
<dd>Executes the query using the specified RDF $model. If called in a list context, returns an array of rows, otherwise returns an RDF::Trine::Iterator object. The iterator returned may be an instance of several subclasses of RDF::Trine::Iterator: <p>* A RDF::Trine::Iterator::Bindings object is returned for query forms producing variable binding results (SELECT queries).</p> <p>* A RDF::Trine::Iterator::Graph object is returned for query forms producing in an RDF graph result (DESCRIBE and CONSTRUCT queries).</p> <p>* A RDF::Trine::Iterator::Boolean object is returned for query forms producing a true/false result (ASK queries).</p> </dd> 
<dt>&quot;execute_plan ( $plan, $context )&quot;</dt> 
<dd>Executes the query plan generated by the &quot;&lt;prepare&quot;&gt; method using the supplied RDF::Query::ExecutionContext object. Return value(s) are the same as for the &quot;&lt;execute&quot;&gt; method.</dd> 
<dt>&quot;prepare_with_named_graphs ( $model, @uris )&quot;</dt> 
 
<dt>&quot;execute_with_named_graphs ( $model, @uris )&quot;</dt> 
<dd>Executes the query using the specified RDF $model, loading the contents of the specified @uris into named graphs immediately prior to matching the query. Otherwise, acts just like &quot;execute&quot;.</dd> 
<dt>&quot;pattern&quot;</dt> 
<dd>Returns the RDF::Query::Algebra::GroupGraphPattern algebra pattern for this query.</dd> 
<dt>&quot;is_update&quot;</dt> 
 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the query as a string in the SPARQL syntax.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the query as a string in the SSE syntax.</dd> 
<dt>&quot;dateparser&quot;</dt> 
<dd>Returns the DateTime::Format::W3CDTF object associated with this query object.</dd> 
<dt>&quot;specifies_update_dataset&quot;</dt> 
<dd>Returns true if the query specifies a custom update dataset via the WITH or USING keywords, false otherwise.</dd> 
<dt>&quot;add_function ( $uri, $function )&quot;</dt> 
<dd>Associates the custom function $function (a CODE reference) with the specified URI, allowing the function to be called by query FILTERs.</dd> 
<dt>&quot;supported_extensions&quot;</dt> 
<dd>Returns a list of URLs representing extensions to SPARQL that are supported by the query engine.</dd> 
<dt>&quot;supported_functions&quot;</dt> 
<dd>Returns a list URLs that may be used as functions in FILTER clauses (and the SELECT clause if the SPARQL 1.1 parser is used).</dd> 
<dt>&quot;add_computed_statement_generator ( $predicate =&gt; \&amp;generator )&quot;</dt> 
<dd>Adds a statement generator for the given $predicate to the query object. This statement generator will be called as &quot;$generator-&gt;( $query, $model, \%bound, $s, $p, $o, $c )&quot; and is expected to return an RDF::Trine::Iterator::Graph object containing statements with $predicate.</dd> 
<dt>&quot;get_computed_statement_generators ( [ $predicate ] )&quot;</dt> 
<dd>Returns an ARRAY reference of computed statement generator closures.</dd> 
<dt>&quot;add_hook_once ( $hook_uri, $function, $token )&quot;</dt> 
<dd>Calls &quot;add_hook&quot; adding the supplied $function only once based on the $token identifier. This may be useful if the only code that is able to add a hook is called many times (in an extension function, for example).</dd> 
<dt>&quot;add_hook ( $hook_uri, $function )&quot;</dt> 
<dd>Associates the custom function $function (a CODE reference) with the RDF::Query code hook specified by $uri. Each function that has been associated with a particular hook will be called (in the order they were registered as hooks) when the hook event occurs. See &quot;Defined Hooks&quot; for more information.</dd> 
<dt>&quot;parsed ()&quot;</dt> 
<dd>Returns the parse tree.</dd> 
<dt>&quot;model&quot;</dt> 
<dd>Returns the RDF::Trine::Model object for this query.</dd> 
<dt>&quot;useragent&quot;</dt> 
<dd>Returns the LWP::UserAgent object used for retrieving web content.</dd> 
<dt>&quot;log ( $key [, $value ] )&quot;</dt> 
<dd>If no logger object is associated with this query object, does nothing. Otherwise, return or set the corresponding value depending on whether a $value is specified.</dd> 
<dt>&quot;logger&quot;</dt> 
<dd>Returns the logger object associated with this query object (if present).</dd> 
<dt>&quot;error ()&quot;</dt> 
<dd>Returns the last error the parser experienced.</dd>
</dl> <h2>DEFINED HOOKS</h2>
<p>The following hook URIs are defined and may be used to extend the query engine functionality using the &quot;add_hook&quot; method:</p>
<dl> 
<dt>http://kasei.us/code/rdf-query/hooks/post-create-model</dt> 
<dd>Called after loading all external files to a temporary model in queries that use FROM and FROM NAMED. <p>Args: ( $query, $model )</p> <p>$query is the RDF::Query object. $model is the RDF::Trine::Model object.</p> </dd> 
<dt>http://kasei.us/code/rdf-query/hooks/post-execute</dt> 
<dd>Called immediately before returning a result iterator from the execute method. <p>Args: ( $query, $model, $iterator )</p> <p>$query is the RDF::Query object. $model is the RDF::Trine::Model object. $iterator is a RDF::Trine::Iterator object.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://www.perlrdf.org/&gt;</p> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2005-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
