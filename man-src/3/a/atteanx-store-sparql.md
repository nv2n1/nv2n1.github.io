---
title: "AtteanX::Store::SPARQL(3)"
name: "atteanx-store-sparql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-store-sparql/"
description: "AtteanX::Store::SPARQL – Attean SPARQL store"
---

<p>AtteanX::Store::SPARQL – Attean SPARQL store</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store = Attean-&gt;get_store('SPARQL')-&gt;new(endpoint_url =&gt; $url);</code></pre><h2>DESCRIPTION</h2>
<p>This implements a simple immutable triple store, which simply allows programmers to use Attean facilities to query remote SPARQL endpoints.</p>
<p>This distribution also brings a corresponding AtteanX::Model::SPARQL, which allows query plans to be made, and a AtteanX::Plan::SPARQLBGP plan class, which contains a rudimentary cost estimate that attempts to avoid sending Cartesian joins to remote endpoints if possible.</p> <h3>Attributes and methods</h3>
<dl> 
<dt>&quot;endpoint_url&quot;</dt> 
<dd>The URL of a remote SPARQL endpoint. Will be coerced into a URI object, so it may be set as a string or whatever. Required attribute.</dd> 
<dt>&quot;ua&quot;</dt> 
<dd>An LWP::UserAgent object to use for remote queries. Will be set to a reasonable default if not supplied.</dd> 
<dt>&quot;get_triples&quot;</dt> 
<dd>Method to query the remote endpoint, as required by Attean::API::TripleStore.</dd> 
<dt>&quot;count_triples&quot;</dt> 
<dd>Reimplemented using an aggregate query for greater efficiency.</dd> 
<dt>&quot;get_sparql($sparql, [ $ua ])&quot;</dt> 
<dd>Will submit the given $sparql query to the above &quot;endpoint_url&quot; attribute. Optionally, you may pass an LWP::UserAgent, if not it will use the user agent set using the &quot;ua&quot; method. Will return an iterator with the results if the request is successful.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/kjetilk/p5-atteanx-store-sparql/issues&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is heavily influenced by RDF::Trine::Store::SPARQL.</p> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2015, 2016 by Kjetil Kjernsmo and Gregory Todd Williams.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
