---
title: "RDF::Trine::Store::Redland(3)"
name: "rdf-trine-store-redland"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-redland/"
description: "RDF::Trine::Store::Redland – Redland-backed RDF store for RDF::Trine"
---

<p>RDF::Trine::Store::Redland – Redland-backed RDF store for RDF::Trine</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store::Redland version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Store::Redland;</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Store::Redland provides an RDF::Trine::Store interface to the Redland RDF store.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store class.</p>
<dl> 
<dt>&quot;new ( $store )&quot;</dt> 
<dd>Returns a new storage object using the supplied RDF::Redland::Model object.</dd> 
<dt>&quot;new_with_config ( $hashref )&quot;</dt> 
<dd>Returns a new storage object configured with a hashref with certain keys as arguments. <p>The &quot;storetype&quot; key must be &quot;Redland&quot; for this backend.</p> <p>The following keys may also be used:</p> </dd>
</dl> <dl> 
<dt>&quot;store_name&quot;</dt> 
<dd>The name of the storage factory (currently &quot;hashes&quot;, &quot;mysql&quot;, &quot;memory&quot;, &quot;file&quot;, &quot;postgresql&quot;, &quot;sqlite&quot;, &quot;tstore&quot;, &quot;uri&quot; or &quot;virtuoso&quot;).</dd> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the storage.</dd> 
<dt>&quot;options&quot;</dt> 
<dd>Any other options to be passed to RDF::Redland::Storage as a hashref.</dd>
</dl> 
<dl> 
<dt>&quot;new_with_object ( $redland_model )&quot;</dt> 
<dd>Initialize the store with a RDF::Redland::Model object.</dd> 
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
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of statements in the store.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the store, false otherwise. If $feature is not specified, returns a list of supported features.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
