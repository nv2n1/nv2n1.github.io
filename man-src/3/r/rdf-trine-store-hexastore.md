---
title: "RDF::Trine::Store::Hexastore(3)"
name: "rdf-trine-store-hexastore"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-hexastore/"
description: "RDF::Trine::Store::Hexastore – RDF store implemented with the hexastore index"
---

<p>RDF::Trine::Store::Hexastore – RDF store implemented with the hexastore index</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store::Hexastore version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Store::Hexastore;</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Store::Hexastore provides an in-memory triple-store based on six-way indexing as popularized by Hexastore.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store class.</p>
<dl> 
<dt>&quot;new ()&quot;</dt> 
<dd>Returns a new storage object.</dd> 
<dt>&quot;new_with_config ( $hashref )&quot;</dt> 
<dd>Returns a new storage object configured with a hashref with certain keys as arguments. <p>The &quot;storetype&quot; key must be &quot;Hexastore&quot; for this backend.</p> <p>This module also supports initializing the store from a file or URL, in which case, a &quot;sources&quot; key may be used. This holds an arrayref of hashrefs. To load a file, you may give the file name with a &quot;file&quot; key in the hashref, and to load a URL, use &quot;url&quot;. See example below. Furthermore, the following keys may be used:</p> </dd>
</dl> <dl> 
<dt>&quot;syntax&quot;</dt> 
<dd>The syntax of the parsed file or URL.</dd> 
<dt>&quot;base_uri&quot;</dt> 
<dd>The base URI to be used for a parsed file.</dd>
</dl> <p>The following example initializes a Hexastore store based on a local file and a remote URL:</p>

<pre>  my $store = RDF::Trine::Store-&gt;new_with_config( {
      storetype =&gt; 'Hexastore',
      sources =&gt; [
          {
              file =&gt; 'test-23.ttl',
              syntax =&gt; 'turtle',
          },
          {
              url =&gt; 'http://www.kjetil.kjernsmo.net/foaf',
              syntax =&gt; 'rdfxml',
          }
  ]});
</pre> <dl> 
<dt>&quot;store ( $filename )&quot;</dt> 
<dd>Write the triples data to a file specified by $filename. This data may be read back in with the &quot;load&quot; method.</dd> 
<dt>&quot;load ( $filename )&quot;</dt> 
<dd>Returns a new Hexastore object with triples data from the specified file.</dd> 
<dt>&quot;temporary_store&quot;</dt> 
<dd>Returns a temporary (empty) triple store.</dd> 
<dt>&quot;get_statements ($subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_pattern ( $bgp [, $context] )&quot;</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the store, false otherwise. If $feature is not specified, returns a list of supported features.</dd> 
<dt>&quot;get_contexts&quot;</dt> 
 
<dt>&quot;add_statement ( $statement [, $context] )&quot;</dt> 
<dd>Adds the specified $statement to the underlying model.</dd> 
<dt>&quot;remove_statement ( $statement [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;remove_statements ( $subject, $predicate, $object [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;etag&quot;</dt> 
<dd>Returns an Etag suitable for use in an HTTP Header.</dd> 
<dt>&quot;nuke&quot;</dt> 
<dd>Permanently removes all the data in the store.</dd> 
<dt>&quot;count_statements ($subject, $predicate, $object)&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
