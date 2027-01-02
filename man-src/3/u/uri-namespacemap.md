---
title: "URI::NamespaceMap(3)"
name: "uri-namespacemap"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-namespacemap/"
description: "URI::NamespaceMap – Class holding a collection of namespaces"
---

<p>URI::NamespaceMap – Class holding a collection of namespaces</p> <h2>VERSION</h2>
<p>Version 1.12</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::NamespaceMap;
  my $map = URI::NamespaceMap-&gt;new( { xsd =&gt; 'http://www.w3.org/2001/XMLSchema#' } );
  $map-&gt;namespace_uri('xsd')-&gt;as_string;
  my $foaf = URI::Namespace-&gt;new( 'http://xmlns.com/foaf/0.1/' );
  $map-&gt;add_mapping(foaf =&gt; $foaf);
  $map-&gt;add_mapping(rdf =&gt; 'http://www.w3.org/1999/02/22-rdf-syntax-ns#' );
  $map-&gt;list_prefixes;  #  ( 'foaf', 'rdf', 'xsd' )
  $map-&gt;foaf; # Returns URI::Namespace object
  while (my ($prefix, $nsURI) = $map-&gt;each_map) {
         $node-&gt;setNamespace($nsURI-&gt;as_string, $prefix); # For use with XML::LibXML
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object to manage multiple namespaces for creating URI::Namespace objects and for serializing.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( [ \%namespaces | @prefixes | @uris ] )&quot;</dt> 
<dd>Returns a new namespace map object. You can pass a hash reference with mappings from local names to namespace URIs (given as string or RDF::Trine::Node::Resource) or namespaces_map with a hashref. <p>You may also pass an arrayref containing just prefixes and/or namespace URIs, and the module will try to guess the missing part. To use this feature, you need RDF::NS::Curated, RDF::NS, XML::CommonNS or RDF::Prefixes, or preferably all of them. With that, you can do e.g.</p>  <pre>  my $map = URI::NamespaceMap-&gt;new( 'rdf', 'xsd', 'foaf' );
    </pre> <p>and have the correct mappings added automatically.</p> </dd> 
<dt>&quot;add_mapping ( $name =&gt; $uri )&quot;</dt> 
<dd>Adds a new namespace to the map. The namespace URI can be passed as string or a URI::Namespace object.</dd> 
<dt>&quot;remove_mapping ( $name )&quot;</dt> 
<dd>Removes a namespace from the map given a prefix.</dd> 
<dt>&quot;namespace_uri ( $name )&quot;</dt> 
<dd>Returns the URI::Namespace object (if any) associated with the given prefix.</dd> 
<dt>$name</dt> 
<dd>This module creates a method for all the prefixes, so you can say e.g.  <pre>  $map-&gt;foaf
    </pre> <p>and get a URI::Namespace object for the FOAF namespace. Since URI::Namespace does the same for local names, you can then say e.g.</p>  <pre>  $map-&gt;foaf-&gt;name
    </pre> <p>to get a full URI.</p> </dd> 
<dt>&quot;list_namespaces&quot;</dt> 
<dd>Returns an array of URI::Namespace objects with all the namespaces.</dd> 
<dt>&quot;list_prefixes&quot;</dt> 
<dd>Returns an array of prefixes.</dd> 
<dt>&quot;each_map&quot;</dt> 
<dd>Returns an 2-element list where the first element is a prefix and the second is the corresponding URI::Namespace object.</dd> 
<dt>&quot;guess_and_add ( @string_or_uri )&quot;</dt> 
<dd>Like in the constructor, an array of strings can be given, and the module will attempt to guess appropriate mappings, and add them to the map.</dd> 
<dt>&quot;uri ( $prefixed_name )&quot;</dt> 
<dd>Returns a URI for an abbreviated string such as 'foaf:Person'.</dd> 
<dt>prefix_for &quot;uri ($uri)&quot;</dt> 
<dd>Returns the associated prefix (or potentially multiple prefixes, when called in list context) for the given URI.</dd> 
<dt>abbreviate &quot;uri ($uri)&quot;</dt> 
<dd>Complement to &quot;namespace_uri&quot;. Returns the given URI in &quot;foo:bar&quot; format or &quot;undef&quot; if it wasn't matched, therefore the idiom  <pre>    my $str = $nsmap-&gt;abbreviate($uri_node) || $uri-&gt;as_string;
    </pre> <p>may be useful for certain serialization tasks.</p> </dd>
</dl> <h2>WARNING</h2>
<p>Avoid using the names 'can', 'isa', 'VERSION', and 'DOES' as namespace prefix, because these names are defined as method for every Perl object by default. The method names 'new' and 'uri' are also forbidden. Names of methods of Moose::Object must also be avoided.</p>
<p>Using them will result in an error.</p> <h2>AUTHORS</h2>
<p>Chris Prather, &quot;&lt;chris@prather.org&gt;&quot; Kjetil Kjernsmo, &quot;&lt;kjetilk@cpan.org&gt;&quot; Gregory Todd Williams, &quot;&lt;gwilliams@cpan.org&gt;&quot; Toby Inkster, &quot;&lt;tobyink@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Dorian Taylor Paul Williams Zakariyya Mughal Chris Prather</p> <h2>BUGS</h2>
<p>Please report any bugs using github &lt;https://github.com/kjetilk/URI-NamespaceMap/issues&gt;</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc URI::NamespaceMap
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012,2013,2014,2015,2016,2017,2018,2019 Gregory Todd Williams, Chris Prather and Kjetil Kjernsmo</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
