---
title: "RDF::Trine::Store::Memory(3)"
name: "rdf-trine-store-memory"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-memory/"
description: "RDF::Trine::Store::Memory – Simple in-memory RDF store"
---

<p>RDF::Trine::Store::Memory – Simple in-memory RDF store</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store::Memory version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Store::Memory;</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Store::Memory provides an in-memory triple-store.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store class.</p>
<dl> 
<dt>&quot;new ()&quot;</dt> 
<dd>Returns a new memory-backed storage object.</dd> 
<dt>&quot;new_with_config ( $hashref )&quot;</dt> 
<dd>Returns a new storage object configured with a hashref with certain keys as arguments. <p>The &quot;storetype&quot; key must be &quot;Memory&quot; for this backend.</p> <p>This module also supports initializing the store from a file or URL, in which case, a &quot;sources&quot; key may be used. This holds an arrayref of hashrefs. To load a file, you may give the file name with a &quot;file&quot; key in the hashref, and to load a URL, use &quot;url&quot;. See example below. Furthermore, the following keys may be used:</p> </dd>
</dl> <dl> 
<dt>&quot;syntax&quot;</dt> 
<dd>The syntax of the parsed file or URL.</dd> 
<dt>&quot;base_uri&quot;</dt> 
<dd>The base URI to be used for a parsed file.</dd> 
<dt>&quot;graph&quot; NOT IMPLEMENTED</dt> 
<dd>Use this URI as a graph name for the contents of the file or URL.</dd>
</dl> <p>The following example initializes a Memory store based on a local file and a remote URL:</p>

<pre>  my $store = RDF::Trine::Store-&gt;new_with_config(
                {
                  storetype =&gt; 'Memory',
                  sources =&gt; [
                    {
                      file =&gt; 'test-23.ttl',
                      syntax =&gt; 'turtle',
                    },
                    {
                      url =&gt; 'http://www.kjetil.kjernsmo.net/foaf',
                      syntax =&gt; 'rdfxml',
                      graph =&gt; 'http://example.org/graph/remote-users'
                    }
                  ]
                });
</pre> <dl> 
<dt>&quot;temporary_store&quot;</dt> 
<dd>Returns a temporary (empty) triple store.</dd> 
<dt>&quot;get_statements ( $subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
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
<dt>&quot;etag&quot;</dt> 
<dd>If the store has the capability and knowledge to support caching, returns a persistent token that will remain consistent as long as the store's data doesn't change. This token is acceptable for use as an HTTP ETag.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of statements in the store.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the store, false otherwise. If $feature is not specified, returns a list of supported features.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
