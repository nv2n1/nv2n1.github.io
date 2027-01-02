---
title: "RDF::Trine::Store::SPARQL(3)"
name: "rdf-trine-store-sparql"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-sparql/"
description: "RDF::Trine::Store::SPARQL – RDF Store proxy for a SPARQL endpoint"
---

<p>RDF::Trine::Store::SPARQL – RDF Store proxy for a SPARQL endpoint</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store::SPARQL version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Store::SPARQL;</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Store::SPARQL provides a RDF::Trine::Store API to interact with a remote SPARQL endpoint.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store class.</p>
<dl> 
<dt>&quot;new ( $url )&quot;</dt> 
<dd>Returns a new storage object that will act as a proxy for the SPARQL endpoint accessible via the supplied $url.</dd> 
<dt>&quot;new_with_config ( $hashref )&quot;</dt> 
<dd>Returns a new storage object configured with a hashref with certain keys as arguments. <p>The &quot;storetype&quot; key must be &quot;SPARQL&quot; for this backend.</p> <p>The following key must also be used:</p> </dd>
</dl> <dl> 
<dt>&quot;url&quot;</dt> 
<dd>The URL of the remote endpoint.</dd>
</dl> 
<dl> 
<dt>&quot;new_with_config ( \%config )&quot;</dt> 
<dd>Returns a new RDF::Trine::Store object based on the supplied configuration hashref.</dd> 
<dt>&quot;get_statements ( $subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_pattern ( $bgp [, $context] )&quot;</dt> 
<dd>Returns an iterator object of all bindings matching the specified graph pattern.</dd> 
<dt>&quot;get_contexts&quot;</dt> 
<dd>Returns an RDF::Trine::Iterator over the RDF::Trine::Node objects comprising the set of contexts of the stored quads.</dd> 
<dt>&quot;add_statement ( $statement [, $context] )&quot;</dt> 
<dd>Adds the specified $statement to the underlying model.</dd> 
<dt>&quot;remove_statement ( $statement [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;remove_statements ( $subject, $predicate, $object [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;count_statements ( $subject, $predicate, $object, $context )&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate, object, and context. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of statements in the store.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the store, false otherwise. If $feature is not specified, returns a list of supported features.</dd> 
<dt>&quot;get_sparql ( $sparql )&quot;</dt> 
<dd>Returns an iterator object of all bindings matching the specified SPARQL query.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
