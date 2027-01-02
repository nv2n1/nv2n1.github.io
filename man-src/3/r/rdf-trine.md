---
title: "RDF::Trine(3)"
name: "rdf-trine"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine/"
description: "RDF::Trine – An RDF Framework for Perl"
---

<p>RDF::Trine – An RDF Framework for Perl</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Trine;
  
  my $store = RDF::Trine::Store::Memory-&gt;new();
  my $model = RDF::Trine::Model-&gt;new($store);
  
  # parse some web data into the model, and print the count of resulting RDF statements
  RDF::Trine::Parser-&gt;parse_url_into_model( 'http://kasei.us/about/foaf.xrdf', $model );
  print $model-&gt;size . " RDF statements parsed\n";
  
  # Create a namespace object for the foaf vocabulary
  my $foaf = RDF::Trine::Namespace-&gt;new( 'http://xmlns.com/foaf/0.1/' );
  
  # Create a node object for the FOAF name property
  my $pred = $foaf-&gt;name;
  # alternatively:
  # my $pred = RDF::Trine::Node::Resource-&gt;new('http://xmlns.com/foaf/0.1/name');
  
  # Create an iterator for all the statements in the model with foaf:name as the predicate
  my $iter = $model-&gt;get_statements(undef, $pred, undef);
  
  # Now print the results
  print "Names of things:\n";
  while (my $st = $iter-&gt;next) {
    my $s = $st-&gt;subject;
    my $name = $st-&gt;object;
    
    # $s and $name have string overloading, so will print correctly
    print "The name of $s is $name\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine provides an Resource Descriptive Framework (RDF) with an emphasis on extensibility, API stability, and the presence of a test suite. The package consists of several components:</p>
<ul> <li>RDF::Trine::Model - RDF model providing access to a triple store. This module would typically be used to access an existing store by a developer looking to &quot;Just get stuff done.&quot;</li> <li>RDF::Trine::Parser - RDF parsers for various serialization formats including RDF/XML, Turtle, RDFa, and RDF/JSON.</li> <li>RDF::Trine::Store::Memory - An in-memory, non-persistant triple store. Typically used for temporary data.</li> <li>RDF::Trine::Store::DBI - A triple store for MySQL, PostgreSQL, and SQLite, based on the relational schema used by Redland. Typically used to for large, persistent data.</li> <li>RDF::Trine::Iterator - Iterator classes for variable bindings and RDF statements, used by RDF::Trine::Store, RDF::Trine::Model, and RDF::Query.</li> <li>RDF::Trine::Namespace - A convenience class for easily constructing RDF::Trine::Node::Resource objects from URI namespaces.</li>
</ul> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;iri ( $iri )&quot;</dt> 
<dd>Returns a RDF::Trine::Node::Resource object with the given IRI value.</dd> 
<dt>&quot;blank ( $id )&quot;</dt> 
<dd>Returns a RDF::Trine::Node::Blank object with the given identifier.</dd> 
<dt>&quot;literal ( $value, $lang, $dt )&quot;</dt> 
<dd>Returns a RDF::Trine::Node::Literal object with the given value and optional language/datatype.</dd> 
<dt>&quot;variable ( $name )&quot;</dt> 
<dd>Returns a RDF::Trine::Node::Variable object with the given variable name.</dd> 
<dt>&quot;statement ( @nodes )&quot;</dt> 
<dd>Returns a RDF::Trine::Statement object with the supplied node objects.</dd> 
<dt>&quot;store ( $config )&quot;</dt> 
<dd>Returns a RDF::Trine::Store object based on the supplied configuration string.</dd> 
<dt>&quot;default_useragent ( [ $ua ] )&quot;</dt> 
<dd>Returns the LWP::UserAgent object used by default for any operation requiring network requests. Ordinarily, the calling code will obtain the default user agent, and clone it before further configuring it for a specific request, thus leaving the default object untouched. <p>If $ua is passed as an argument, sets the global default user agent to this object.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.perlrdf.org/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
