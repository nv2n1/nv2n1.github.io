---
title: "XML::LibXML::Element(3)"
name: "xml-libxml-element"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-element/"
description: "XML::LibXML::Element – XML::LibXML Class for Element Nodes"
---

<p>XML::LibXML::Element – XML::LibXML Class for Element Nodes</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  # Only methods specific to Element nodes are listed here,
  # see the XML::LibXML::Node manpage for other methods
  $node = XML::LibXML::Element-&gt;new( $name );
  $node-&gt;setAttribute( $aname, $avalue );
  $node-&gt;setAttributeNS( $nsURI, $aname, $avalue );
  $avalue = $node-&gt;getAttribute( $aname );
  $avalue = $node-&gt;getAttributeNS( $nsURI, $aname );
  $attrnode = $node-&gt;getAttributeNode( $aname );
  $attrnode = $node-&gt;getAttributeNodeNS( $namespaceURI, $aname );
  $node-&gt;removeAttribute( $aname );
  $node-&gt;removeAttributeNS( $nsURI, $aname );
  $boolean = $node-&gt;hasAttribute( $aname );
  $boolean = $node-&gt;hasAttributeNS( $nsURI, $aname );
  @nodes = $node-&gt;getChildrenByTagName($tagname);
  @nodes = $node-&gt;getChildrenByTagNameNS($nsURI,$tagname);
  @nodes = $node-&gt;getChildrenByLocalName($localname);
  @nodes = $node-&gt;getElementsByTagName($tagname);
  @nodes = $node-&gt;getElementsByTagNameNS($nsURI,$localname);
  @nodes = $node-&gt;getElementsByLocalName($localname);
  $node-&gt;appendWellBalancedChunk( $chunk );
  $node-&gt;appendText( $PCDATA );
  $node-&gt;appendTextNode( $PCDATA );
  $node-&gt;appendTextChild( $childname , $PCDATA );
  $node-&gt;setNamespace( $nsURI , $nsPrefix, $activate );
  $node-&gt;setNamespaceDeclURI( $nsPrefix, $newURI );
  $node-&gt;setNamespaceDeclPrefix( $oldPrefix, $newPrefix );</code></pre><h2>METHODS</h2>
<p>The class inherits from XML::LibXML::Node. The documentation for Inherited methods is not listed here.</p>
<p>Many functions listed here are extensively documented in the DOM Level 3 specification (&lt;http://www.w3.org/TR/DOM-Level-3-Core/&gt;). Please refer to the specification for extensive documentation.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>  $node = XML::LibXML::Element-&gt;new( $name );
    </pre> <p>This function creates a new node unbound to any DOM.</p> </dd> 
<dt>setAttribute</dt> 
<dd> <pre>  $node-&gt;setAttribute( $aname, $avalue );
    </pre> <p>This method sets or replaces the node's attribute $aname to the value $avalue</p> </dd> 
<dt>setAttributeNS</dt> 
<dd> <pre>  $node-&gt;setAttributeNS( $nsURI, $aname, $avalue );
    </pre> <p>Namespace-aware version of &quot;setAttribute&quot;, where $nsURI is a namespace URI, $aname is a qualified name, and $avalue is the value. The namespace URI may be null (empty or undefined) in order to create an attribute which has no namespace.</p> <p>The current implementation differs from DOM in the following aspects</p> <p>If an attribute with the same local name and namespace URI already exists on the element, but its prefix differs from the prefix of $aname, then this function is supposed to change the prefix (regardless of namespace declarations and possible collisions). However, the current implementation does rather the opposite. If a prefix is declared for the namespace URI in the scope of the attribute, then the already declared prefix is used, disregarding the prefix specified in $aname. If no prefix is declared for the namespace, the function tries to declare the prefix specified in $aname and dies if the prefix is already taken by some other namespace.</p> <p>According to DOM Level 2 specification, this method can also be used to create or modify special attributes used for declaring XML namespaces (which belong to the namespace &quot;http://www.w3.org/2000/xmlns/&quot; and have prefix or name &quot;xmlns&quot;). This should work since version 1.61, but again the implementation differs from DOM specification in the following: if a declaration of the same namespace prefix already exists on the element, then changing its value via this method automatically changes the namespace of all elements and attributes in its scope. This is because in libxml2 the namespace URI of an element is not static but is computed from a pointer to a namespace declaration attribute.</p> </dd> 
<dt>getAttribute</dt> 
<dd> <pre>  $avalue = $node-&gt;getAttribute( $aname );
    </pre> <p>If $node has an attribute with the name $aname, the value of this attribute will get returned.</p> </dd> 
<dt>getAttributeNS</dt> 
<dd> <pre>  $avalue = $node-&gt;getAttributeNS( $nsURI, $aname );
    </pre> <p>Retrieves an attribute value by local name and namespace URI.</p> </dd> 
<dt>getAttributeNode</dt> 
<dd> <pre>  $attrnode = $node-&gt;getAttributeNode( $aname );
    </pre> <p>Retrieve an attribute node by name. If no attribute with a given name exists, &quot;undef&quot; is returned.</p> </dd> 
<dt>getAttributeNodeNS</dt> 
<dd> <pre>  $attrnode = $node-&gt;getAttributeNodeNS( $namespaceURI, $aname );
    </pre> <p>Retrieves an attribute node by local name and namespace URI. If no attribute with a given localname and namespace exists, &quot;undef&quot; is returned.</p> </dd> 
<dt>removeAttribute</dt> 
<dd> <pre>  $node-&gt;removeAttribute( $aname );
    </pre> <p>The method removes the attribute $aname from the node's attribute list, if the attribute can be found.</p> </dd> 
<dt>removeAttributeNS</dt> 
<dd> <pre>  $node-&gt;removeAttributeNS( $nsURI, $aname );
    </pre> <p>Namespace version of &quot;removeAttribute&quot;</p> </dd> 
<dt>hasAttribute</dt> 
<dd> <pre>  $boolean = $node-&gt;hasAttribute( $aname );
    </pre> <p>This function tests if the named attribute is set for the node. If the attribute is specified, TRUE (1) will be returned, otherwise the return value is FALSE (0).</p> </dd> 
<dt>hasAttributeNS</dt> 
<dd> <pre>  $boolean = $node-&gt;hasAttributeNS( $nsURI, $aname );
    </pre> <p>namespace version of &quot;hasAttribute&quot;</p> </dd> 
<dt>getChildrenByTagName</dt> 
<dd> <pre>  @nodes = $node-&gt;getChildrenByTagName($tagname);
    </pre> <p>The function gives direct access to all child elements of the current node with a given tagname, where tagname is a qualified name, that is, in case of namespace usage it may consist of a prefix and local name. This function makes things a lot easier if one needs to handle big data sets. A special tagname '*' can be used to match any name.</p> <p>If this function is called in SCALAR context, it returns the number of elements found.</p> </dd> 
<dt>getChildrenByTagNameNS</dt> 
<dd> <pre>  @nodes = $node-&gt;getChildrenByTagNameNS($nsURI,$tagname);
    </pre> <p>Namespace version of &quot;getChildrenByTagName&quot;. A special nsURI '*' matches any namespace URI, in which case the function behaves just like &quot;getChildrenByLocalName&quot;.</p> <p>If this function is called in SCALAR context, it returns the number of elements found.</p> </dd> 
<dt>getChildrenByLocalName</dt> 
<dd> <pre>  @nodes = $node-&gt;getChildrenByLocalName($localname);
    </pre> <p>The function gives direct access to all child elements of the current node with a given local name. It makes things a lot easier if one needs to handle big data sets. A special &quot;localname&quot; '*' can be used to match any local name.</p> <p>If this function is called in SCALAR context, it returns the number of elements found.</p> </dd> 
<dt>getElementsByTagName</dt> 
<dd> <pre>  @nodes = $node-&gt;getElementsByTagName($tagname);
    </pre> <p>This function is part of the spec. It fetches all descendants of a node with a given tagname, where &quot;tagname&quot; is a qualified name, that is, in case of namespace usage it may consist of a prefix and local name. A special &quot;tagname&quot; '*' can be used to match any tag name.</p> <p>In SCALAR context this function returns an XML::LibXML::NodeList object.</p> </dd> 
<dt>getElementsByTagNameNS</dt> 
<dd> <pre>  @nodes = $node-&gt;getElementsByTagNameNS($nsURI,$localname);
    </pre> <p>Namespace version of &quot;getElementsByTagName&quot; as found in the DOM spec. A special &quot;localname&quot; '*' can be used to match any local name and &quot;nsURI&quot; '*' can be used to match any namespace URI.</p> <p>In SCALAR context this function returns an XML::LibXML::NodeList object.</p> </dd> 
<dt>getElementsByLocalName</dt> 
<dd> <pre>  @nodes = $node-&gt;getElementsByLocalName($localname);
    </pre> <p>This function is not found in the DOM specification. It is a mix of getElementsByTagName and getElementsByTagNameNS. It will fetch all tags matching the given local-name. This allows one to select tags with the same local name across namespace borders.</p> <p>In SCALAR context this function returns an XML::LibXML::NodeList object.</p> </dd> 
<dt>appendWellBalancedChunk</dt> 
<dd> <pre>  $node-&gt;appendWellBalancedChunk( $chunk );
    </pre> <p>Sometimes it is necessary to append a string coded XML Tree to a node. <i>appendWellBalancedChunk</i> will do the trick for you. But this is only done if the String is &quot;well-balanced&quot;.</p> <p><i>Note that </i><b><i>appendWellBalancedChunk()</i></b><i> is only left for compatibility reasons</i>. Implicitly it uses</p>  <pre>  my $fragment = $parser-&gt;parse_balanced_chunk( $chunk );
   $node-&gt;appendChild( $fragment );
    </pre> <p>This form is more explicit and makes it easier to control the flow of a script.</p> </dd> 
<dt>appendText</dt> 
<dd> <pre>  $node-&gt;appendText( $PCDATA );
    </pre> <p>alias for <b>appendTextNode()</b>.</p> </dd> 
<dt>appendTextNode</dt> 
<dd> <pre>  $node-&gt;appendTextNode( $PCDATA );
    </pre> <p>This wrapper function lets you add a string directly to an element node.</p> </dd> 
<dt>appendTextChild</dt> 
<dd> <pre>  $node-&gt;appendTextChild( $childname , $PCDATA );
    </pre> <p>Somewhat similar with &quot;appendTextNode&quot;: It lets you set an Element, that contains only a &quot;text node&quot; directly by specifying the name and the text content.</p> </dd> 
<dt>setNamespace</dt> 
<dd> <pre>  $node-&gt;setNamespace( $nsURI , $nsPrefix, $activate );
    </pre> <p><b>setNamespace()</b> allows one to apply a namespace to an element. The function takes three parameters: 1. the namespace URI, which is required and the two optional values prefix, which is the namespace prefix, as it should be used in child elements or attributes as well as the additional activate parameter. If prefix is not given, undefined or empty, this function tries to create a declaration of the default namespace.</p> <p>The activate parameter is most useful: If this parameter is set to FALSE (0), a new namespace declaration is simply added to the element while the element's namespace itself is not altered. Nevertheless, activate is set to TRUE (1) on default. In this case the namespace is used as the node's effective namespace. This means the namespace prefix is added to the node name and if there was a namespace already active for the node, it will be replaced (but its declaration is not removed from the document). A new namespace declaration is only created if necessary (that is, if the element is already in the scope of a namespace declaration associating the prefix with the namespace URI, then this declaration is reused).</p> <p>The following example may clarify this:</p>  <pre>  my $e1 = $doc-&gt;createElement(&quot;bar&quot;);
   $e1-&gt;setNamespace(&quot;http://foobar.org&quot;, &quot;foo&quot;)
    </pre> <p>results</p>  <pre>  &lt;foo:bar xmlns:foo=&quot;http://foobar.org&quot;/&gt;
    </pre> <p>while</p>  <pre>  my $e2 = $doc-&gt;createElement(&quot;bar&quot;);
   $e2-&gt;setNamespace(&quot;http://foobar.org&quot;, &quot;foo&quot;,0)
    </pre> <p>results only</p>  <pre>  &lt;bar xmlns:foo=&quot;http://foobar.org&quot;/&gt;
    </pre> <p>By using $activate == 0 it is possible to create multiple namespace declarations on a single element.</p> <p>The function fails if it is required to create a declaration associating the prefix with the namespace URI but the element already carries a declaration with the same prefix but different namespace URI.</p> </dd> 
<dt>setNamespaceDeclURI</dt> 
<dd> <pre>  $node-&gt;setNamespaceDeclURI( $nsPrefix, $newURI );
    </pre> <p>EXPERIMENTAL IN 1.61 !</p> <p>This function manipulates directly with an existing namespace declaration on an element. It takes two parameters: the prefix by which it looks up the namespace declaration and a new namespace URI which replaces its previous value.</p> <p>It returns 1 if the namespace declaration was found and changed, 0 otherwise.</p> <p>All elements and attributes (even those previously unbound from the document) for which the namespace declaration determines their namespace belong to the new namespace after the change.</p> <p>If the new URI is undef or empty, the nodes have no namespace and no prefix after the change. Namespace declarations once nulled in this way do not further appear in the serialized output (but do remain in the document for internal integrity of libxml2 data structures).</p> <p>This function is NOT part of any DOM API.</p> </dd> 
<dt>setNamespaceDeclPrefix</dt> 
<dd> <pre>  $node-&gt;setNamespaceDeclPrefix( $oldPrefix, $newPrefix );
    </pre> <p>EXPERIMENTAL IN 1.61 !</p> <p>This function manipulates directly with an existing namespace declaration on an element. It takes two parameters: the old prefix by which it looks up the namespace declaration and a new prefix which is to replace the old one.</p> <p>The function dies with an error if the element is in the scope of another declaration whose prefix equals to the new prefix, or if the change should result in a declaration with a non-empty prefix but empty namespace URI. Otherwise, it returns 1 if the namespace declaration was found and changed and 0 if not found.</p> <p>All elements and attributes (even those previously unbound from the document) for which the namespace declaration determines their namespace change their prefix to the new value.</p> <p>If the new prefix is undef or empty, the namespace declaration becomes a declaration of a default namespace. The corresponding nodes drop their namespace prefix (but remain in the, now default, namespace). In this case the function fails, if the containing element is in the scope of another default namespace declaration.</p> <p>This function is NOT part of any DOM API.</p> </dd>
</dl> <h2>OVERLOADING</h2>
<p>XML::LibXML::Element overloads hash dereferencing to provide access to the element's attributes. For non-namespaced attributes, the attribute name is the hash key, and the attribute value is the hash value. For namespaced attributes, the hash key is qualified with the namespace URI, using Clark notation.</p>
<p>Perl's &quot;tied hash&quot; feature is used, which means that the hash gives you read-write access to the element's attributes. For more information, see XML::LibXML::AttributeHash</p> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
