---
title: "RDF::Trine::Store(3)"
name: "rdf-trine-store"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store/"
description: "RDF::Trine::Store – RDF triplestore base class"
---

<p>RDF::Trine::Store – RDF triplestore base class</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store version 1.019</p> <h2>DESCRIPTION</h2>
<p>RDF::Trine::Store provides a base class and common API for implementations of triple/quadstores for use with the RDF::Trine framework. In general, it should be used only be people implementing new stores. For interacting with stores (e.g. to read, insert, and delete triples) the RDF::Trine::Model interface should be used (using the model as an intermediary between the client/user and the underlying store).</p>
<p>To be used by the RDF::Trine framework, store implementations must implement a set of required functionality:</p>
<ul> <li>&quot;new&quot;</li> <li>&quot;get_statements&quot;</li> <li>&quot;get_contexts&quot;</li> <li>&quot;add_statement&quot;</li> <li>&quot;remove_statement&quot;</li> <li>&quot;count_statements&quot;</li> <li>&quot;supports&quot;</li>
</ul>
<p>Implementations may also provide the following methods if a native implementation would be more efficient than the default provided by RDF::Trine::Store:</p>
<ul> <li>&quot;get_pattern&quot;</li> <li>&quot;get_sparql&quot;</li> <li>&quot;remove_statements&quot;</li> <li>&quot;size&quot;</li> <li>&quot;nuke&quot;</li> <li>&quot;_begin_bulk_ops&quot;</li> <li>&quot;_end_bulk_ops&quot;</li>
</ul> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $data )&quot;</dt> 
<dd>Returns a new RDF::Trine::Store object based on the supplied data value. This constructor delegates to one of the following methods depending on the value of $data: <p>* &quot;new_with_string&quot; if $data is not a reference</p> <p>* &quot;new_with_config&quot; if $data is a HASH reference</p> <p>* &quot;new_with_object&quot; if $data is a blessed object</p> </dd> 
<dt>&quot;new_with_string ( $config )&quot;</dt> 
<dd>Returns a new RDF::Trine::Store object based on the supplied configuration string. The format of the string specifies the Store subclass to be instantiated as well as any required constructor arguments. These are separated by a semicolon. An example configuration string for the DBI store would be:  <pre> DBI;mymodel;DBI:mysql:database=rdf;user;password
    </pre> <p>The format of the constructor arguments (everything after the first ';') is specific to the Store subclass.</p> </dd> 
<dt>&quot;new_with_config ( \%config )&quot;</dt> 
<dd>Returns a new RDF::Trine::Store object based on the supplied configuration hashref. This requires the the Store subclass to be supplied with a &quot;storetype&quot; key, while other keys are required by the Store subclasses, please refer to each subclass for specific documentation. <p>An example invocation for the DBI store may be:</p>  <pre>  my $store = RDF::Trine::Store-&gt;new_with_config({
                storetype =&gt; 'DBI',
                name      =&gt; 'mymodel',
                dsn       =&gt; 'DBI:mysql:database=rdf',
                username  =&gt; 'dahut',
                password  =&gt; 'Str0ngPa55w0RD'
              });
    </pre> </dd> 
<dt>&quot;new_with_object ( $object )&quot;</dt> 
<dd>Returns a new RDF::Trine::Store object based on the supplied opaque $object. If the $object is recognized by an available backend as being sufficient to construct a store object, the store object will be returned. Otherwise undef will be returned.</dd> 
<dt>&quot;nuke&quot;</dt> 
<dd>Permanently removes the store and its data.</dd> 
<dt>&quot;class_by_name ( $name )&quot;</dt> 
<dd>Returns the class of the storage implementation with the given name. For example, 'Memory' would return 'RDF::Trine::Store::Memory'.</dd> 
<dt>&quot;temporary_store&quot;</dt> 
<dd>Returns a new temporary triplestore (using appropriate default values).</dd> 
<dt>&quot;get_statements ($subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_contexts&quot;</dt> 
<dd>Returns an RDF::Trine::Iterator over the RDF::Trine::Node objects comprising the set of contexts of the stored quads.</dd> 
<dt>&quot;add_statement ( $statement [, $context] )&quot;</dt> 
<dd>Adds the specified $statement to the underlying model.</dd> 
<dt>&quot;remove_statement ( $statement [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;remove_statements ( $subject, $predicate, $object [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;count_statements ($subject, $predicate, $object)&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of statements in the store.</dd> 
<dt>&quot;etag&quot;</dt> 
<dd>If the store has the capability and knowledge to support caching, returns a persistent token that will remain consistent as long as the store's data doesn't change. This token is acceptable for use as an HTTP ETag.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the store, false otherwise. If $feature is not specified, returns a list of supported features.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
