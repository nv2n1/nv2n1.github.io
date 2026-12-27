---
title: "XML::LibXML::Node(3)"
name: "xml-libxml-node"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-node/"
description: "XML::LibXML::Node – Abstract Base Class of XML::LibXML Nodes"
---

<p>XML::LibXML::Node – Abstract Base Class of XML::LibXML Nodes</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  $name = $node-&gt;nodeName;
  $node-&gt;setNodeName( $newName );
  $bool = $node-&gt;isSameNode( $other_node );
  $bool = $node-&gt;isEqual( $other_node );
  $num = $node-&gt;unique_key;
  $content = $node-&gt;nodeValue;
  $content = $node-&gt;textContent;
  $type = $node-&gt;nodeType;
  $node-&gt;unbindNode();
  $childnode = $node-&gt;removeChild( $childnode );
  $oldnode = $node-&gt;replaceChild( $newNode, $oldNode );
  $node-&gt;replaceNode($newNode);
  $childnode = $node-&gt;appendChild( $childnode );
  $childnode = $node-&gt;addChild( $childnode );
  $node = $parent-&gt;addNewChild( $nsURI, $name );
  $node-&gt;addSibling($newNode);
  $newnode =$node-&gt;cloneNode( $deep );
  $parentnode = $node-&gt;parentNode;
  $nextnode = $node-&gt;nextSibling();
  $nextnode = $node-&gt;nextNonBlankSibling();
  $prevnode = $node-&gt;previousSibling();
  $prevnode = $node-&gt;previousNonBlankSibling();
  $boolean = $node-&gt;hasChildNodes();
  $childnode = $node-&gt;firstChild;
  $childnode = $node-&gt;lastChild;
  $documentnode = $node-&gt;ownerDocument;
  $node = $node-&gt;getOwner;
  $node-&gt;setOwnerDocument( $doc );
  $node-&gt;insertBefore( $newNode, $refNode );
  $node-&gt;insertAfter( $newNode, $refNode );
  @nodes = $node-&gt;findnodes( $xpath_expression );
  $result = $node-&gt;find( $xpath );
  print $node-&gt;findvalue( $xpath );
  $bool = $node-&gt;exists( $xpath_expression );
  @childnodes = $node-&gt;childNodes();
  @childnodes = $node-&gt;nonBlankChildNodes();
  $xmlstring = $node-&gt;toString($format,$docencoding);
  $c14nstring = $node-&gt;toStringC14N();
  $c14nstring = $node-&gt;toStringC14N($with_comments, $xpath_expression , $xpath_context);
  $c14nstring = $node-&gt;toStringC14N_v1_1();
  $c14nstring = $node-&gt;toStringC14N_v1_1($with_comments, $xpath_expression , $xpath_context);
  $ec14nstring = $node-&gt;toStringEC14N();
  $ec14nstring = $node-&gt;toStringEC14N($with_comments, $xpath_expression, $inclusive_prefix_list);
  $ec14nstring = $node-&gt;toStringEC14N($with_comments, $xpath_expression, $xpath_context, $inclusive_prefix_list);
  $str = $doc-&gt;serialize($format);
  $localname = $node-&gt;localname;
  $nameprefix = $node-&gt;prefix;
  $uri = $node-&gt;namespaceURI();
  $boolean = $node-&gt;hasAttributes();
  @attributelist = $node-&gt;attributes();
  $URI = $node-&gt;lookupNamespaceURI( $prefix );
  $prefix = $node-&gt;lookupNamespacePrefix( $URI );
  $node-&gt;normalize;
  @nslist = $node-&gt;getNamespaces;
  $node-&gt;removeChildNodes();
  $strURI = $node-&gt;baseURI();
  $node-&gt;setBaseURI($strURI);
  $node-&gt;nodePath();
  $lineno = $node-&gt;line_number();</code></pre><h2>DESCRIPTION</h2>
<p>XML::LibXML::Node defines functions that are common to all Node Types. An XML::LibXML::Node should never be created standalone, but as an instance of a high level class such as XML::LibXML::Element or XML::LibXML::Text. The class itself should provide only common functionality. In XML::LibXML each node is part either of a document or a document-fragment. Because of this there is no node without a parent. This may causes confusion with &quot;unbound&quot; nodes.</p> <h2>METHODS</h2>
<p>Many functions listed here are extensively documented in the DOM Level 3 specification (&lt;http://www.w3.org/TR/DOM-Level-3-Core/&gt;). Please refer to the specification for extensive documentation.</p>
<dl> 
<dt>nodeName</dt> 
<dd> <pre>  $name = $node-&gt;nodeName;
    </pre> <p>Returns the node's name. This function is aware of namespaces and returns the full name of the current node (&quot;prefix:localname&quot;).</p> <p>Since 1.62 this function also returns the correct DOM names for node types with constant names, namely: #text, #cdata-section, #comment, #document, #document-fragment.</p> </dd> 
<dt>setNodeName</dt> 
<dd> <pre>  $node-&gt;setNodeName( $newName );
    </pre> <p>In very limited situations, it is useful to change a nodes name. In the DOM specification this should throw an error. This Function is aware of namespaces.</p> </dd> 
<dt>isSameNode</dt> 
<dd> <pre>  $bool = $node-&gt;isSameNode( $other_node );
    </pre> <p>returns TRUE (1) if the given nodes refer to the same node structure, otherwise FALSE (0) is returned.</p> </dd> 
<dt>isEqual</dt> 
<dd> <pre>  $bool = $node-&gt;isEqual( $other_node );
    </pre> <p>deprecated version of <b>isSameNode()</b>.</p> <p><i>NOTE</i> isEqual will change behaviour to follow the DOM specification</p> </dd> 
<dt>unique_key</dt> 
<dd> <pre>  $num = $node-&gt;unique_key;
    </pre> <p>This function is not specified for any DOM level. It returns a key guaranteed to be unique for this node, and to always be the same value for this node. In other words, two node objects return the same key if and only if isSameNode indicates that they are the same node.</p> <p>The returned key value is useful as a key in hashes.</p> </dd> 
<dt>nodeValue</dt> 
<dd> <pre>  $content = $node-&gt;nodeValue;
    </pre> <p>If the node has any content (such as stored in a &quot;text node&quot;) it can get requested through this function.</p> <p><i>NOTE:</i> Element Nodes have no content per definition. To get the text value of an Element use <b>textContent()</b> instead!</p> </dd> 
<dt>textContent</dt> 
<dd> <pre>  $content = $node-&gt;textContent;
    </pre> <p>this function returns the content of all text nodes in the descendants of the given node as specified in DOM.</p> </dd> 
<dt>nodeType</dt> 
<dd> <pre>  $type = $node-&gt;nodeType;
    </pre> <p>Return a numeric value representing the node type of this node. The module XML::LibXML by default exports constants for the node types (see the EXPORT section in the XML::LibXML manual page).</p> </dd> 
<dt>unbindNode</dt> 
<dd> <pre>  $node-&gt;unbindNode();
    </pre> <p>Unbinds the Node from its siblings and Parent, but not from the Document it belongs to. If the node is not inserted into the DOM afterwards, it will be lost after the program terminates. From a low level view, the unbound node is stripped from the context it is and inserted into a (hidden) document-fragment.</p> </dd> 
<dt>removeChild</dt> 
<dd> <pre>  $childnode = $node-&gt;removeChild( $childnode );
    </pre> <p>This will unbind the Child Node from its parent $node. The function returns the unbound node. If $childnode is not a child of the given Node the function will fail.</p> </dd> 
<dt>replaceChild</dt> 
<dd> <pre>  $oldnode = $node-&gt;replaceChild( $newNode, $oldNode );
    </pre> <p>Replaces the $oldNode with the $newNode. The $oldNode will be unbound from the Node. This function differs from the DOM L2 specification, in the case, if the new node is not part of the document, the node will be imported first.</p> </dd> 
<dt>replaceNode</dt> 
<dd> <pre>  $node-&gt;replaceNode($newNode);
    </pre> <p>This function is very similar to <b>replaceChild()</b>, but it replaces the node itself rather than a childnode. This is useful if a node found by any XPath function, should be replaced.</p> </dd> 
<dt>appendChild</dt> 
<dd> <pre>  $childnode = $node-&gt;appendChild( $childnode );
    </pre> <p>The function will add the $childnode to the end of $node's children. The function should fail, if the new childnode is already a child of $node. This function differs from the DOM L2 specification, in the case, if the new node is not part of the document, the node will be imported first.</p> </dd> 
<dt>addChild</dt> 
<dd> <pre>  $childnode = $node-&gt;addChild( $childnode );
    </pre> <p>As an alternative to <b>appendChild()</b> one can use the <b>addChild()</b> function. This function is a bit faster, because it avoids all DOM conformity checks. Therefore this function is quite useful if one builds XML documents in memory where the order and ownership (&quot;ownerDocument&quot;) is assured.</p> <p><b>addChild()</b> uses libxml2's own <b>xmlAddChild()</b> function. Thus it has to be used with extra care: If a text node is added to a node and the node itself or its last childnode is as well a text node, the node to add will be merged with the one already available. The current node will be removed from memory after this action. Because perl is not aware of this action, the perl instance is still available. XML::LibXML will catch the loss of a node and refuse to run any function called on that node.</p>  <pre>  my $t1 = $doc-&gt;createTextNode( &quot;foo&quot; );
   my $t2 = $doc-&gt;createTextNode( &quot;bar&quot; );
   $t1-&gt;addChild( $t2 );       # is OK
   my $val = $t2-&gt;nodeValue(); # will fail, script dies
    </pre> <p>Also <b>addChild()</b> will not check if the added node belongs to the same document as the node it will be added to. This could lead to inconsistent documents and in more worse cases even to memory violations, if one does not keep track of this issue.</p> <p>Although this sounds like a lot of trouble, <b>addChild()</b> is useful if a document is built from a stream, such as happens sometimes in SAX handlers or filters.</p> <p>If you are not sure about the source of your nodes, you better stay with <b>appendChild()</b>, because this function is more user friendly in the sense of being more error tolerant.</p> </dd> 
<dt>addNewChild</dt> 
<dd> <pre>  $node = $parent-&gt;addNewChild( $nsURI, $name );
    </pre> <p>Similar to addChild(), this function uses low level libxml2 functionality to provide faster interface for DOM building. <b><i>addNewChild()</i></b><i></i> uses xmlNewChild() to create a new node on a given parent element.</p> <p><b>addNewChild()</b> has two parameters $nsURI and $name, where $nsURI is an (optional) namespace URI. $name is the fully qualified element name; <b>addNewChild()</b> will determine the correct prefix if necessary.</p> <p>The function returns the newly created node.</p> <p>This function is very useful for DOM building, where a created node can be directly associated with its parent. <i>NOTE</i> this function is not part of the DOM specification and its use will limit your code to XML::LibXML.</p> </dd> 
<dt>addSibling</dt> 
<dd> <pre>  $node-&gt;addSibling($newNode);
    </pre> <p><b>addSibling()</b> allows adding an additional node to the end of a nodelist, defined by the given node.</p> </dd> 
<dt>cloneNode</dt> 
<dd> <pre>  $newnode =$node-&gt;cloneNode( $deep );
    </pre> <p><i>cloneNode</i> creates a copy of $node. When $deep is set to 1 (true) the function will copy all child nodes as well. If $deep is 0 only the current node will be copied. Note that in case of element, attributes are copied even if $deep is 0.</p> <p>Note that the behavior of this function for $deep=0 has changed in 1.62 in order to be consistent with the DOM spec (in older versions attributes and namespace information was not copied for elements).</p> </dd> 
<dt>parentNode</dt> 
<dd> <pre>  $parentnode = $node-&gt;parentNode;
    </pre> <p>Returns simply the Parent Node of the current node.</p> </dd> 
<dt>nextSibling</dt> 
<dd> <pre>  $nextnode = $node-&gt;nextSibling();
    </pre> <p>Returns the next sibling if any .</p> </dd> 
<dt>nextNonBlankSibling</dt> 
<dd> <pre>  $nextnode = $node-&gt;nextNonBlankSibling();
    </pre> <p>Returns the next non-blank sibling if any (a node is blank if it is a Text or CDATA node consisting of whitespace only). This method is not defined by DOM.</p> </dd> 
<dt>previousSibling</dt> 
<dd> <pre>  $prevnode = $node-&gt;previousSibling();
    </pre> <p>Analogous to <i>getNextSibling</i> the function returns the previous sibling if any.</p> </dd> 
<dt>previousNonBlankSibling</dt> 
<dd> <pre>  $prevnode = $node-&gt;previousNonBlankSibling();
    </pre> <p>Returns the previous non-blank sibling if any (a node is blank if it is a Text or CDATA node consisting of whitespace only). This method is not defined by DOM.</p> </dd> 
<dt>hasChildNodes</dt> 
<dd> <pre>  $boolean = $node-&gt;hasChildNodes();
    </pre> <p>If the current node has child nodes this function returns TRUE (1), otherwise it returns FALSE (0, not undef).</p> </dd> 
<dt>firstChild</dt> 
<dd> <pre>  $childnode = $node-&gt;firstChild;
    </pre> <p>If a node has child nodes this function will return the first node in the child list.</p> </dd> 
<dt>lastChild</dt> 
<dd> <pre>  $childnode = $node-&gt;lastChild;
    </pre> <p>If the $node has child nodes this function returns the last child node.</p> </dd> 
<dt>ownerDocument</dt> 
<dd> <pre>  $documentnode = $node-&gt;ownerDocument;
    </pre> <p>Through this function it is always possible to access the document the current node is bound to.</p> </dd> 
<dt>getOwner</dt> 
<dd> <pre>  $node = $node-&gt;getOwner;
    </pre> <p>This function returns the node the current node is associated with. In most cases this will be a document node or a document fragment node.</p> </dd> 
<dt>setOwnerDocument</dt> 
<dd> <pre>  $node-&gt;setOwnerDocument( $doc );
    </pre> <p>This function binds a node to another DOM. This method unbinds the node first, if it is already bound to another document.</p> <p>This function is the opposite calling of XML::LibXML::Document's <b>adoptNode()</b> function. Because of this it has the same limitations with Entity References as <b>adoptNode()</b>.</p> </dd> 
<dt>insertBefore</dt> 
<dd> <pre>  $node-&gt;insertBefore( $newNode, $refNode );
    </pre> <p>The method inserts $newNode before $refNode. If $refNode is undefined, the newNode will be set as the new last child of the parent node. This function differs from the DOM L2 specification, in the case, if the new node is not part of the document, the node will be imported first, automatically.</p> <p>$refNode has to be passed to the function even if it is undefined:</p>  <pre>  $node-&gt;insertBefore( $newNode, undef ); # the same as $node-&gt;appendChild( $newNode );
   $node-&gt;insertBefore( $newNode ); # wrong
    </pre> <p>Note, that the reference node has to be a direct child of the node the function is called on. Also, $newChild is not allowed to be an ancestor of the new parent node.</p> </dd> 
<dt>insertAfter</dt> 
<dd> <pre>  $node-&gt;insertAfter( $newNode, $refNode );
    </pre> <p>The method inserts $newNode after $refNode. If $refNode is undefined, the newNode will be set as the new last child of the parent node.</p> <p>Note, that $refNode has to be passed explicitly even if it is undef.</p> </dd> 
<dt>findnodes</dt> 
<dd> <pre>  @nodes = $node-&gt;findnodes( $xpath_expression );
    </pre> <p><i>findnodes</i> evaluates the xpath expression (XPath 1.0) on the current node and returns the resulting node set as an array. In scalar context, returns an XML::LibXML::NodeList object.</p> <p>The xpath expression can be passed either as a string, or as a XML::LibXML::XPathExpression object.</p> <p><i>NOTE ON NAMESPACES AND XPATH</i>:</p> <p>A common mistake about XPath is to assume that node tests consisting of an element name with no prefix match elements in the default namespace. This assumption is wrong - by XPath specification, such node tests can only match elements that are in no (i.e. null) namespace.</p> <p>So, for example, one cannot match the root element of an XHTML document with &quot;$node-&gt;find('/html')&quot; since '/html' would only match if the root element &quot;&lt;html&gt;&quot; had no namespace, but all XHTML elements belong to the namespace http://www.w3.org/1999/xhtml. (Note that &quot;xmlns=&quot;...&quot;&quot; namespace declarations can also be specified in a DTD, which makes the situation even worse, since the XML document looks as if there was no default namespace).</p> <p>There are several possible ways to deal with namespaces in XPath:</p> </dd>
</dl> <ul> <li>The recommended way is to use the XML::LibXML::XPathContext module to define an explicit context for XPath evaluation, in which a document independent prefix-to-namespace mapping can be defined. For example:  <pre>  my $xpc = XML::LibXML::XPathContext-&gt;new;
  $xpc-&gt;registerNs('x', 'http://www.w3.org/1999/xhtml');
  $xpc-&gt;find('/x:html',$node);
    </pre> </li> <li>Another possibility is to use prefixes declared in the queried document (if known). If the document declares a prefix for the namespace in question (and the context node is in the scope of the declaration), &quot;XML::LibXML&quot; allows you to use the prefix in the XPath expression, e.g.:  <pre>  $node-&gt;find('/x:html');
    </pre> </li>
</ul> <p>See also XML::LibXML::XPathContext-&gt;findnodes.</p> <dl> 
<dt>find</dt> 
<dd> <pre>  $result = $node-&gt;find( $xpath );
    </pre> <p><i>find</i> evaluates the XPath 1.0 expression using the current node as the context of the expression, and returns the result depending on what type of result the XPath expression had. For example, the XPath &quot;1 * 3 + 52&quot; results in a XML::LibXML::Number object being returned. Other expressions might return an XML::LibXML::Boolean object, or an XML::LibXML::Literal object (a string). Each of those objects uses Perl's overload feature to &quot;do the right thing&quot; in different contexts.</p> <p>The xpath expression can be passed either as a string, or as a XML::LibXML::XPathExpression object.</p> <p>See also XML::LibXML::XPathContext-&gt;find.</p> </dd> 
<dt>findvalue</dt> 
<dd> <pre>  print $node-&gt;findvalue( $xpath );
    </pre> <p><i>findvalue</i> is exactly equivalent to:</p>  <pre>  $node-&gt;find( $xpath )-&gt;to_literal;
    </pre> <p>That is, it returns the literal value of the results. This enables you to ensure that you get a string back from your search, allowing certain shortcuts. This could be used as the equivalent of XSLT's &lt;xsl:value-of select=&quot;some_xpath&quot;/&gt;.</p> <p>See also XML::LibXML::XPathContext-&gt;findvalue.</p> <p>The xpath expression can be passed either as a string, or as a XML::LibXML::XPathExpression object.</p> </dd> 
<dt>exists</dt> 
<dd> <pre>  $bool = $node-&gt;exists( $xpath_expression );
    </pre> <p>This method behaves like <i>findnodes</i>, except that it only returns a boolean value (1 if the expression matches a node, 0 otherwise) and may be faster than <i>findnodes</i>, because the XPath evaluation may stop early on the first match (this is true for libxml2 &gt;= 2.6.27).</p> <p>For XPath expressions that do not return node-set, the method returns true if the returned value is a non-zero number or a non-empty string.</p> </dd> 
<dt>childNodes</dt> 
<dd> <pre>  @childnodes = $node-&gt;childNodes();
    </pre> <p><i>childNodes</i> implements a more intuitive interface to the childnodes of the current node. It enables you to pass all children directly to a &quot;map&quot; or &quot;grep&quot;. If this function is called in scalar context, a XML::LibXML::NodeList object will be returned.</p> </dd> 
<dt>nonBlankChildNodes</dt> 
<dd> <pre>  @childnodes = $node-&gt;nonBlankChildNodes();
    </pre> <p>This is like <i>childNodes</i>, but returns only non-blank nodes (where a node is blank if it is a Text or CDATA node consisting of whitespace only). This method is not defined by DOM.</p> </dd> 
<dt>toString</dt> 
<dd> <pre>  $xmlstring = $node-&gt;toString($format,$docencoding);
    </pre> <p>This method is similar to the method &quot;toString&quot; of a XML::LibXML::Document but for a single node. It returns a string consisting of XML serialization of the given node and all its descendants. Unlike &quot;XML::LibXML::Document::toString&quot;, in this case the resulting string is by default a character string (UTF-8 encoded with UTF8 flag on). An optional flag $format controls indentation, as in &quot;XML::LibXML::Document::toString&quot;. If the second optional $docencoding flag is true, the result will be a byte string in the document encoding (see &quot;XML::LibXML::Document::actualEncoding&quot;).</p> </dd> 
<dt>toStringC14N</dt> 
<dd> <pre>  $c14nstring = $node-&gt;toStringC14N();
  $c14nstring = $node-&gt;toStringC14N($with_comments, $xpath_expression , $xpath_context);
    </pre> <p>The function is similar to <b>toString()</b>. Instead of simply serializing the document tree, it transforms it as it is specified in the XML-C14N Specification (see &lt;http://www.w3.org/TR/xml-c14n&gt;). Such transformation is known as canonization.</p> <p>If $with_comments is 0 or not defined, the result-document will not contain any comments that exist in the original document. To include comments into the canonized document, $with_comments has to be set to 1.</p> <p>The parameter $xpath_expression defines the nodeset of nodes that should be visible in the resulting document. This can be used to filter out some nodes. One has to note, that only the nodes that are part of the nodeset, will be included into the result-document. Their child-nodes will not exist in the resulting document, unless they are part of the nodeset defined by the xpath expression.</p> <p>If $xpath_expression is omitted or empty, <b>toStringC14N()</b> will include all nodes in the given sub-tree, using the following XPath expressions: with comments</p>  <pre>  (. | .//node() | .//@* | .//namespace::*)
    </pre> <p>and without comments</p>  <pre>  (. | .//node() | .//@* | .//namespace::*)[not(self::comment())]
    </pre> <p>An optional parameter $xpath_context can be used to pass an XML::LibXML::XPathContext object defining the context for evaluation of $xpath_expression. This is useful for mapping namespace prefixes used in the XPath expression to namespace URIs. Note, however, that $node will be used as the context node for the evaluation, not the context node of $xpath_context!</p> </dd> 
<dt>toStringC14N_v1_1</dt> 
<dd> <pre>  $c14nstring = $node-&gt;toStringC14N_v1_1();
  $c14nstring = $node-&gt;toStringC14N_v1_1($with_comments, $xpath_expression , $xpath_context);
    </pre> <p>This function behaves like <b>toStringC14N()</b> except that it uses the &quot;XML_C14N_1_1&quot; constant for canonicalising using the &quot;C14N 1.1 spec&quot;.</p> </dd> 
<dt>toStringEC14N</dt> 
<dd> <pre>  $ec14nstring = $node-&gt;toStringEC14N();
  $ec14nstring = $node-&gt;toStringEC14N($with_comments, $xpath_expression, $inclusive_prefix_list);
  $ec14nstring = $node-&gt;toStringEC14N($with_comments, $xpath_expression, $xpath_context, $inclusive_prefix_list);
    </pre> <p>The function is similar to <b>toStringC14N()</b> but follows the XML-EXC-C14N Specification (see &lt;http://www.w3.org/TR/xml-exc-c14n&gt;) for exclusive canonization of XML.</p> <p>The arguments $with_comments, $xpath_expression, $xpath_context are as in <b>toStringC14N()</b>. An ARRAY reference can be passed as the last argument $inclusive_prefix_list, listing namespace prefixes that are to be handled in the manner described by the Canonical XML Recommendation (i.e. preserved in the output even if the namespace is not used). C.f. the spec for details.</p> </dd> 
<dt>serialize</dt> 
<dd> <pre>  $str = $doc-&gt;serialize($format);
    </pre> <p>An alias for <b>toString()</b>. This function was name added to be more consistent with libxml2.</p> </dd> 
<dt>serialize_c14n</dt> 
<dd>An alias for <b>toStringC14N()</b>.</dd> 
<dt>serialize_exc_c14n</dt> 
<dd>An alias for <b>toStringEC14N()</b>.</dd> 
<dt>localname</dt> 
<dd> <pre>  $localname = $node-&gt;localname;
    </pre> <p>Returns the local name of a tag. This is the part behind the colon.</p> </dd> 
<dt>prefix</dt> 
<dd> <pre>  $nameprefix = $node-&gt;prefix;
    </pre> <p>Returns the prefix of a tag. This is the part before the colon.</p> </dd> 
<dt>namespaceURI</dt> 
<dd> <pre>  $uri = $node-&gt;namespaceURI();
    </pre> <p>returns the URI of the current namespace.</p> </dd> 
<dt>hasAttributes</dt> 
<dd> <pre>  $boolean = $node-&gt;hasAttributes();
    </pre> <p>returns 1 (TRUE) if the current node has any attributes set, otherwise 0 (FALSE) is returned.</p> </dd> 
<dt>attributes</dt> 
<dd> <pre>  @attributelist = $node-&gt;attributes();
    </pre> <p>This function returns all attributes and namespace declarations assigned to the given node.</p> <p>Because XML::LibXML does not implement namespace declarations and attributes the same way, it is required to test what kind of node is handled while accessing the functions result.</p> <p>If this function is called in array context the attribute nodes are returned as an array. In scalar context, the function will return a XML::LibXML::NamedNodeMap object.</p> </dd> 
<dt>lookupNamespaceURI</dt> 
<dd> <pre>  $URI = $node-&gt;lookupNamespaceURI( $prefix );
    </pre> <p>Find a namespace URI by its prefix starting at the current node.</p> </dd> 
<dt>lookupNamespacePrefix</dt> 
<dd> <pre>  $prefix = $node-&gt;lookupNamespacePrefix( $URI );
    </pre> <p>Find a namespace prefix by its URI starting at the current node.</p> <p><i>NOTE</i> Only the namespace URIs are meant to be unique. The prefix is only document related. Also the document might have more than a single prefix defined for a namespace.</p> </dd> 
<dt>normalize</dt> 
<dd> <pre>  $node-&gt;normalize;
    </pre> <p>This function normalizes adjacent text nodes. This function is not as strict as libxml2's <b>xmlTextMerge()</b> function, since it will not free a node that is still referenced by the perl layer.</p> </dd> 
<dt>getNamespaces</dt> 
<dd> <pre>  @nslist = $node-&gt;getNamespaces;
    </pre> <p>If a node has any namespaces defined, this function will return these namespaces. Note, that this will not return all namespaces that are in scope, but only the ones declared explicitly for that node.</p> <p>Although getNamespaces is available for all nodes, it only makes sense if used with element nodes.</p> </dd> 
<dt>removeChildNodes</dt> 
<dd> <pre>  $node-&gt;removeChildNodes();
    </pre> <p>This function is not specified for any DOM level: It removes all childnodes from a node in a single step. Other than the libxml2 function itself (xmlFreeNodeList), this function will not immediately remove the nodes from the memory. This saves one from getting memory violations, if there are nodes still referred to from the Perl level.</p> </dd> 
<dt>baseURI ()</dt> 
<dd> <pre>  $strURI = $node-&gt;baseURI();
    </pre> <p>Searches for the base URL of the node. The method should work on both XML and HTML documents even if base mechanisms for these are completely different. It returns the base as defined in RFC 2396 sections &quot;5.1.1. Base URI within Document Content&quot; and &quot;5.1.2. Base URI from the Encapsulating Entity&quot;. However it does not return the document base (5.1.3), use method &quot;URI&quot; of &quot;XML::LibXML::Document&quot; for this.</p> </dd> 
<dt>setBaseURI ($strURI)</dt> 
<dd> <pre>  $node-&gt;setBaseURI($strURI);
    </pre> <p>This method only does something useful for an element node in an XML document. It sets the xml:base attribute on the node to $strURI, which effectively sets the base URI of the node to the same value.</p> <p>Note: For HTML documents this behaves as if the document was XML which may not be desired, since it does not effectively set the base URI of the node. See RFC 2396 appendix D for an example of how base URI can be specified in HTML.</p> </dd> 
<dt>nodePath</dt> 
<dd> <pre>  $node-&gt;nodePath();
    </pre> <p>This function is not specified for any DOM level: It returns a canonical structure based XPath for a given node.</p> </dd> 
<dt>line_number</dt> 
<dd> <pre>  $lineno = $node-&gt;line_number();
    </pre> <p>This function returns the line number where the tag was found during parsing. If a node is added to the document the line number is 0. Problems may occur, if a node from one document is passed to another one.</p> <p>IMPORTANT: Due to limitations in the libxml2 library line numbers greater than 65535 will be returned as 65535. Please see &lt;http://bugzilla.gnome.org/show_bug.cgi?id=325533&gt; for more details.</p> <p>Note: <b>line_number()</b> is special to XML::LibXML and not part of the DOM specification.</p> <p>If the line_numbers flag of the parser was not activated before parsing, <b>line_number()</b> will always return 0.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
