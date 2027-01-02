---
title: "Test::RDF::Trine::Store(3)"
name: "test-rdf-trine-store"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-rdf-trine-store/"
description: "Test::RDF::Trine::Store – A collection of functions to test RDF::Trine::Stores"
---

<p>Test::RDF::Trine::Store – A collection of functions to test RDF::Trine::Stores</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine version 1.019</p> <h2>SYNOPSIS</h2>
<p>For example, to test a Memory store, do something like:</p><pre><code>        use Test::RDF::Trine::Store qw(all_store_tests number_of_tests);
        use Test::More tests =&gt; 1 + Test::RDF::Trine::Store::number_of_tests;
        use RDF::Trine qw(iri variable store literal);
        use RDF::Trine::Store;
        my $data = Test::RDF::Trine::Store::create_data;
        my $store       = RDF::Trine::Store::Memory-&gt;temporary_store();
        isa_ok( $store, 'RDF::Trine::Store::Memory' );
        Test::RDF::Trine::Store::all_store_tests($store, $data);</code></pre><h2>DESCRIPTION</h2>
<p>This module packages a few functions that you can call to test a RDF::Trine::Store, also if it is outside of the main RDF-Trine distribution.</p>
<p>There are different functions that will test different parts of the functionality, but you should run them all at some point, thus for the most part, you would just like to run the &quot;all_store_tests&quot; function for quad stores and &quot;all_triple_store_tests&quot; for triple stores (i.e. stores that doesn't support named graphs).</p>
<p>All the below functions are exported.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;number_of_tests&quot;</dt> 
<dd>Returns the number of tests run with &quot;all_store_tests&quot;.</dd> 
<dt>&quot;number_of_triple_tests&quot;</dt> 
<dd>Returns the number of tests run with &quot;all_triple_store_tests&quot;.</dd> 
<dt>&quot;create_data&quot;</dt> 
<dd>Returns a hashref with generated test data nodes to be used by other tests.</dd> 
<dt>&quot;all_store_tests ($store, $data, $todo, $args)&quot;</dt> 
<dd>Will run all available tests for the given store, given the data from &quot;create_data&quot;. You may also set a third argument to some true value to mark all tests as TODO in case the store is in development. <p>Finally, an $args hashref can be passed. Valid keys are &quot;update_sleep&quot; (see the function with the same name below) and &quot;suppress_dupe_tests&quot; if the store should skip duplicate detection, &quot;quads_unsupported&quot; if the store is a triple store.</p> </dd> 
<dt>&quot;all_triple_store_tests ($store, $data, $todo, $args)&quot;</dt> 
<dd>Will run tests for the given <b>triple</b> store, i.e. a store that only accepts triples, given the data from &quot;create_data&quot;. You may also set a third argument to some true value to mark all tests as TODO in case the store is in development. <p>For $args, see above.</p> </dd> 
<dt>&quot;add_quads($store, $args, @quads)&quot;</dt> 
<dd>Helper function to add an array of quads to the given store.</dd> 
<dt>&quot;add_triples($store, $args, @triples)&quot;</dt> 
<dd>Helper function to add an array of triples to the given store.</dd> 
<dt>&quot;contexts_tests( $store, $args )&quot;</dt> 
<dd>Testing contexts (aka. &quot;graphs&quot;)</dd> 
<dt>&quot;add_statement_tests_simple( $store, $args, $data-&gt;{ex} )&quot;</dt> 
<dd>Tests to check add_statement.</dd> 
<dt>&quot;bulk_add_statement_tests_simple( $store, $args, $data-&gt;{ex} )&quot;</dt> 
<dd>Tests to check add_statement.</dd> 
<dt>&quot;literals_tests_simple( $store, $args, $data-&gt;{ex})&quot;</dt> 
<dd>Tests to check literals support.</dd> 
<dt>&quot;blank_node_tests_quads( $store, $args, $data-&gt;{ex} )&quot;</dt> 
<dd>Tests to check blank node support for quads.</dd> 
<dt>&quot;blank_node_tests_triples( $store, $args, $data-&gt;{ex} )&quot;</dt> 
<dd>Tests to check blank node support for triples.</dd> 
<dt>&quot;count_statements_tests_simple( $store, $args,	 $data-&gt;{ex} )&quot;</dt> 
<dd>Tests to check that counts are correct.</dd> 
<dt>&quot;count_statements_tests_quads( $store, $args, $data-&gt;{ex} )&quot;</dt> 
<dd>Count statement tests for quads.</dd> 
<dt>&quot;count_statements_tests_triples( $store, $args, $data-&gt;{ex}, $data-&gt;{nil} )&quot;</dt> 
<dd>More tests for counts, with triples.</dd> 
<dt>&quot;get_statements_tests_triples( $store, $args, $data-&gt;{ex} )&quot;</dt> 
<dd>Tests for getting statements using triples.</dd> 
<dt>&quot;get_statements_tests_quads( $store, $args, $data-&gt;{ex}, $data-&gt;{nil}	)&quot;</dt> 
<dd>Tests for getting statements using quads.</dd> 
<dt>&quot;get_pattern_tests( $store, $args, $data-&gt;{ex} )&quot;</dt> 
<dd>Tests for getting statements using with get_pattern.</dd> 
<dt>&quot;remove_statement_tests( $store, $args, $data-&gt;{ex}, @{$data-&gt;{names}} );&quot;</dt> 
<dd>Tests for removing statements.</dd> 
<dt>&quot;update_sleep ( \%args )&quot;</dt> 
<dd>If $args{ update_sleep } is defined, sleeps for that many seconds. This function is called after update operations to aid in testing stores that perform updates asynchronously.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt; and Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;
</pre>
