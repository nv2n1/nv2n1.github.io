---
title: "RDF::Trine::NamespaceMap(3)"
name: "rdf-trine-namespacemap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-namespacemap/"
description: "RDF::Trine::NamespaceMap – Collection of Namespaces"
---

<p>RDF::Trine::NamespaceMap – Collection of Namespaces</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::NamespaceMap version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::NamespaceMap;
    my $map = RDF::Trine::NamespaceMap-&gt;new( \%namespaces );
    $serializer-&gt;serialize_model_to_string( $model, namespaces =&gt; $map );
    $map-&gt;add_mapping( foaf =&gt; 'http://xmlns.com/foaf/0.1/' );
    my $foaf_namespace = $map-&gt;foaf;
    my $foaf_person    = $map-&gt;foaf('Person');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object to manage multiple namespaces for creating RDF::Trine::Node::Resource objects and for serializing.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( [ \%namespaces ] )&quot;</dt> 
<dd>Returns a new namespace map object. You can pass a hash reference with mappings from local names to namespace URIs (given as string or RDF::Trine::Node::Resource).</dd> 
<dt>&quot;add_mapping ( $name =&gt; $uri )&quot;</dt> 
<dd>Adds a new namespace to the map. The namespace URI can be passed as string or some object, that provides an uri_value method.</dd> 
<dt>&quot;remove_mapping ( $name )&quot;</dt> 
<dd>Removes a namespace from the map.</dd> 
<dt>&quot;namespace_uri ( $name )&quot;</dt> 
<dd>Returns the namespace object (if any) associated with the given name.</dd> 
<dt>&quot;list_namespaces&quot;</dt> 
<dd>Returns an array of RDF::Trine::Namespace objects with all the namespaces.</dd> 
<dt>&quot;list_prefixes&quot;</dt> 
<dd>Returns an array of prefixes.</dd> 
<dt>&quot;uri ( $prefixed_name )&quot;</dt> 
<dd>Returns a URI (as RDF::Trine::Node::Resource) for an abbreviated string such as 'foaf:Person'.</dd> 
<dt>prefix_for &quot;uri ($uri)&quot;</dt> 
<dd>Returns the associated prefix (or potentially multiple prefixes, in list context) for the given URI.</dd> 
<dt>abbreviate &quot;uri ($uri)&quot;</dt> 
<dd>Complement to &quot;namespace_uri&quot;. Returns the given URI in &quot;foo:bar&quot; format or &quot;undef&quot; if it wasn't matched, therefore the idiom  <pre>    my $str = $nsmap-&gt;abbreviate($uri_node) || $uri_node-&gt;uri_value;
    </pre> <p>may be useful for certain serialization tasks.</p> </dd>
</dl> <h2>WARNING</h2>
<p>Avoid using the names 'can', 'isa', 'VERSION', and 'DOES' as namespace prefix, because these names are defined as method for every Perl object by default. The method names 'new' and 'uri' are also forbidden.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
