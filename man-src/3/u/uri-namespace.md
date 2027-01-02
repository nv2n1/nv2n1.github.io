---
title: "URI::Namespace(3)"
name: "uri-namespace"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-namespace/"
description: "URI::Namespace – A namespace URI/IRI class with autoload methods"
---

<p>URI::Namespace – A namespace URI/IRI class with autoload methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::Namespace;
  my $foaf = URI::Namespace-&gt;new( 'http://xmlns.com/foaf/0.1/' );
  print $foaf-&gt;as_string;
  print $foaf-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object with a URI/IRI attribute, typically used prefix-namespace pairs, typically used in XML, RDF serializations, etc. The local part can be used as a method, these are autoloaded.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $string | URI | IRI )&quot;</dt> 
<dd>This is the constructor. You may pass a string with a URI or a URI object.</dd> 
<dt>&quot;uri ( [ $local_part ] )&quot;</dt> 
<dd>Returns a URI object with the namespace IRI. Optionally, the method can take a local part as argument, in which case, it will return the namespace URI with the local part appended.</dd> 
<dt>&quot;iri ( [ $local_part ] )&quot;</dt> 
<dd>Returns a IRI object with the namespace IRI. Optionally, the method can take a local part as argument, in which case, it will return the namespace IRI with the local part appended.</dd> 
<dt>&quot;local_part ( $uri )&quot;</dt> 
<dd>Returns the local part string if the given argument URI (which may be a string, URI or IRI object) matches the namespace URI, or &quot;undef&quot; if not.</dd>
</dl>
<p>The following methods from URI can be used on an URI::Namespace object: &quot;as_string&quot;, &quot;as_iri&quot;, &quot;canonical&quot;, &quot;eq&quot;, &quot;abs&quot;, &quot;rel&quot;.</p>
<p>One important usage for this module is to enable you to create URIs for full URIs, e.g.:</p>

<pre>  print $foaf-&gt;Person-&gt;as_string;
</pre>
<p>will return</p>

<pre>  http://xmlns.com/foaf/0.1/Person
</pre> <h2>FURTHER DETAILS</h2>
<p>See URI::NamespaceMap for further details about authors, license, etc.</p>
