---
title: "XML::LibXML::Namespace(3)"
name: "xml-libxml-namespace"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-namespace/"
description: "XML::LibXML::Namespace – XML::LibXML Namespace Implementation"
---

<p>XML::LibXML::Namespace – XML::LibXML Namespace Implementation</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  # Only methods specific to Namespace nodes are listed here,
  # see the XML::LibXML::Node manpage for other methods
  my $ns = XML::LibXML::Namespace-&gt;new($nsURI);
  print $ns-&gt;nodeName();
  print $ns-&gt;name();
  $localname = $ns-&gt;getLocalName();
  print $ns-&gt;getData();
  print $ns-&gt;getValue();
  print $ns-&gt;value();
  $known_uri = $ns-&gt;getNamespaceURI();
  $known_prefix = $ns-&gt;getPrefix();
  $key = $ns-&gt;unique_key();</code></pre><h2>DESCRIPTION</h2>
<p>Namespace nodes are returned by both $element-&gt;findnodes('namespace::foo') or by $node-&gt;<b>getNamespaces()</b>.</p>
<p>The namespace node API is not part of any current DOM API, and so it is quite minimal. It should be noted that namespace nodes are <i>not</i> a sub class of XML::LibXML::Node, however Namespace nodes act a lot like attribute nodes, and similarly named methods will return what you would expect if you treated the namespace node as an attribute. Note that in order to fix several inconsistencies between the API and the documentation, the behavior of some functions have been changed in 1.64.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  my $ns = XML::LibXML::Namespace-&gt;new($nsURI);
    </pre> <p>Creates a new Namespace node. Note that this is not a 'node' as an attribute or an element node. Therefore you can't do call all XML::LibXML::Node Functions. All functions available for this node are listed below.</p> <p>Optionally you can pass the prefix to the namespace constructor. If this second parameter is omitted you will create a so called default namespace. Note, the newly created namespace is not bound to any document or node, therefore you should not expect it to be available in an existing document.</p> </dd> 
<dt>declaredURI</dt> 
<dd>Returns the URI for this namespace.</dd> 
<dt>declaredPrefix</dt> 
<dd>Returns the prefix for this namespace.</dd> 
<dt>nodeName</dt> 
<dd> <pre>  print $ns-&gt;nodeName();
    </pre> <p>Returns &quot;xmlns:prefix&quot;, where prefix is the prefix for this namespace.</p> </dd> 
<dt>name</dt> 
<dd> <pre>  print $ns-&gt;name();
    </pre> <p>Alias for <b>nodeName()</b></p> </dd> 
<dt>getLocalName</dt> 
<dd> <pre>  $localname = $ns-&gt;getLocalName();
    </pre> <p>Returns the local name of this node as if it were an attribute, that is, the prefix associated with the namespace.</p> </dd> 
<dt>getData</dt> 
<dd> <pre>  print $ns-&gt;getData();
    </pre> <p>Returns the URI of the namespace, i.e. the value of this node as if it were an attribute.</p> </dd> 
<dt>getValue</dt> 
<dd> <pre>  print $ns-&gt;getValue();
    </pre> <p>Alias for <b>getData()</b></p> </dd> 
<dt>value</dt> 
<dd> <pre>  print $ns-&gt;value();
    </pre> <p>Alias for <b>getData()</b></p> </dd> 
<dt>getNamespaceURI</dt> 
<dd> <pre>  $known_uri = $ns-&gt;getNamespaceURI();
    </pre> <p>Returns the string &quot;http://www.w3.org/2000/xmlns/&quot;</p> </dd> 
<dt>getPrefix</dt> 
<dd> <pre>  $known_prefix = $ns-&gt;getPrefix();
    </pre> <p>Returns the string &quot;xmlns&quot;</p> </dd> 
<dt>unique_key</dt> 
<dd> <pre>  $key = $ns-&gt;unique_key();
    </pre> <p>This method returns a key guaranteed to be unique for this namespace, and to always be the same value for this namespace. Two namespace objects return the same key if and only if they have the same prefix and the same URI. The returned key value is useful as a key in hashes.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
