---
title: "domNode(3)"
name: "domnode"
section: "3"
letter: "d"
url: "/docs/linux/man/3-domnode/"
description: "domNode – Manipulates an instance of a DOM node object"
---

<p>domNode – Manipulates an instance of a DOM node object</p> <h2>SYNOPSIS</h2>
<pre><code> $nodeObject method  arg arg ...
</code></pre><h2>DESCRIPTION</h2>
<p>This command manipulates one particular instance of a DOM node object. <i>method</i> indicates a specific method of the node class. These methods should closely conform to the W3C recommendation &quot;Document Object Model (Core) Level 1&quot; (http://www.w3.org/TR/REC-DOM-Level-1/level-one-core.html) as well to parts of the W3C draft &quot;XML Pointer Language (XPointer)&quot; (http://www.w3.org/TR/1998/WD-xptr-19980303). Please note, that the XPointer methods are deprecated. Use DOM methods or XPath expressions instead of them.</p>
<p>The selectNodes method implements the &quot;XML Path Language (XPath) Version 1.0&quot; W3C recommendation 16 November 1999 (http://www.w3.org/TR/1999/REC-xpath-19991116). Look at these documents for a deeper understanding of the functionality.</p>
<p>The valid methods are:</p>
<dl> 
<dt><b></b><b>nodeType</b><b></b></dt> 
<dd>Returns the node type of that node object. This can be: ELEMENT_NODE, TEXT_NODE, CDATA_SECTION_NODE, COMMENT_NODE or PROCESSING_INSTRUCTION_NODE.</dd> 
<dt><b></b><b>nodeName</b><b></b></dt> 
<dd>Returns the node name of that node object. This is the element (tag) name for element nodes (type ELEMENT_NODE), the processing-instruction target for processing-instructions, &quot;#text&quot; for text node, &quot;#comment&quot; for comment nodes or &quot;#cdata&quot; for cdata section nodes.</dd> 
<dt><b></b><b>nodeValue</b><b> </b><i>?newValue?</i><b></b></dt> 
<dd>Returns the value of that node object. This is the text or the data for element nodes of type TEXT_NODE, COMMENT_NODE, PROCESSING_INSTRUCTION_NODE or CDATA_SECTION_NODE). Otherwise it is empty. If the node is a TEXT_NODE, COMMENT_NODE or PROCESSING_INSTRUCTION_NODE and the optional argument <i>newValue</i> is given, the node is set to that value.</dd> 
<dt><b></b><b>hasChildNodes</b><b></b></dt> 
<dd>Returns 1 if the node has children. Otherwise 0 is returned.</dd> 
<dt><b></b><b>parentNode</b><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Returns the parent node.</dd> 
<dt><b></b><b>childNodes</b><b></b></dt> 
<dd>Returns a list of direct children node objects.</dd> 
<dt><b></b><b>childNodesLive</b><b></b></dt> 
<dd>Returns a &quot;live&quot; nodeList object of the child nodes of the node in the sense of the DOM recommendation. This nodeList object is &quot;live&quot; in the sense that, for instance, changes to the children of the node object that it was created from are immediately reflected in the nodes returned by the NodeList accessors; it is not a static snapshot of the content of the node. The two accessors known by the nodeList object are &quot;item &lt;index&gt;&quot;, which returns the indexth item in the collection, and &quot;length&quot;, which returns the number of nodes in the list.</dd> 
<dt><b></b><b>firstChild</b><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Returns the first child as a node object.</dd> 
<dt><b></b><b>lastChild</b><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Returns the last child as a node object.</dd> 
<dt><b></b><b>nextSibling</b><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Returns the next sibling relative to the current node as a node object.</dd> 
<dt><b></b><b>previousSibling</b><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Returns the next sibling relative to the current node as a node object.</dd> 
<dt><b></b><b>getElementsByTagName</b><b> </b><i>name</i><b></b></dt> 
<dd>Returns a list of all elements in the subtree matching (glob style) <i>name</i>.</dd> 
<dt><b></b><b>getElementsByTagNameNS</b><b> </b><i>uri</i><b> </b><i>localname</i><b></b></dt> 
<dd>Returns a list of all elements in the subtree matching (glob style) <i>localname</i> and having the given namespace <i>uri</i>.</dd> 
<dt><b></b><b>getElementById</b><b> </b><i>id</i><b></b></dt> 
<dd>Returns the node having an id attribute with value <i>id</i> or the empty string if no node has an id attribute with that value.</dd> 
<dt><b></b><b>hasAttribute</b><b> </b><i>attributeName</i><b></b></dt> 
<dd>Returns 1 if the object node contains an attribute with name <i>attributeName</i> . Otherwise 0 is returned.</dd> 
<dt><b></b><b>getAttribute</b><b> </b><i>attributeName ?defaultValue?</i><b></b></dt> 
<dd>Returns the value of the attribute <i>attributeName</i>. If the attribute is not available <i>defaultValue</i> is returned.</dd> 
<dt><b></b><b>setAttribute</b><b> </b><i>attributeName newValue ?attributeName newValue ...?</i><b></b></dt> 
<dd>Sets the value for one or more attributes. Every <i>attributeName</i> is set to the corresponding <i>newValue</i>. If there isn't an attribute for one or more of the <i>attributeName</i>, this will create that attribute. It is not recommended to set attributes that look like XML namespace declarations.</dd> 
<dt><b></b><b>removeAttribute</b><b> </b><i>attributeName</i><b></b></dt> 
<dd>Removes the attribute <i>attributeName</i>.</dd> 
<dt><b></b><b>hasAttributeNS</b><b> </b><i>uri</i><b> </b><i>localName</i><b></b></dt> 
<dd>Returns 1 if the object node contains an attribute with the local name <i>localName</i> within the namespace <i>uri</i>. Otherwise 0 is returned.</dd> 
<dt><b></b><b>getAttributeNS</b><b> </b><i>uri</i><b> </b><i>localName ?defaultValue?</i><b></b></dt> 
<dd>Returns the value of the attribute with the local name <i>localName</i> within the namespace URI <i>uri</i>. If the node dosn't have that attribute the <i>defaultValue</i> is returned.</dd> 
<dt><b></b><b>setAttributeNS</b><b> </b><i>uri qualifiedName newValue ?uri qualifiedName newValue ...?</i><b></b></dt> 

</dl> <p>Sets the value for one or more full qualified attributes. Every attribute <i>qualifiedName</i> with the namespace URI <i>uri</i> will be set to <i>newValue</i>. This will create a new attribute, if it wasn't available before. If you want to set an attribute within a namespace you must specify the attribute name with prefix, even if you want to set an already existing attribute to a new value. While searching, if the attribute already exists, only the given <i>uri</i> and the localname of the <i>qualifiedName</i> is used.</p>

 <pre>$node setAttributeNS &quot;http://some.uri.com/wow&quot; prefix:attr1 attrValue</pre> <p>If the uri is the empty string and the attribute name has no prefix, this method has the same effect as the method <b>setAttribute</b>.</p>

 <pre>$node setAttributeNS &quot;&quot; attri &quot;some Value&quot;</pre> <p>With the exceptions of the special prefixes &quot;xmlns&quot; and &quot;xml&quot; you always must provide a non empty <i>uri</i> if your <i>qualifiedName</i> has a prefix. It is not recommended to set XML namespace declarations. The effects are complicated and not always obvious up to resulting a not well-formed serializations after further processing.</p> <dl> 
<dt><b></b><b>removeAttributeNS</b><b> </b><i>uri</i><b> </b><i>localName</i><b></b></dt> 
<dd>Removes the attribute with the local name <i>localName</i> within the namespace <i>uri</i>.</dd> 
<dt><b></b><b>attributes</b><b> </b><b>?attributeNamePattern?</b><b></b></dt> 
<dd>Returns information about the attributes matching the <i>attributeNamePattern</i>. If <i>attributeNamePattern</i> isn't given, information about all attributes are returned. The return value is a Tcl list, the elements just the attribute name in case of non namespaced attributes and three element sublists for namespaced attributes. In case of an &quot;ordinary&quot; namespaced attribute, the sublist elements are {&lt;localname&gt; &lt;prefix&gt; &lt;namespace_uri&gt;}. In the special case of an XML namespace declaration it is {&lt;the prefix defined&gt; &lt;localname&gt; &quot;&quot;}.</dd> 
<dt><b></b><b>attributeNames</b><b> </b><b>?attributeNamePattern?</b><b></b></dt> 
<dd>Returns a flat list of all attributes names (as found in the XML source) matching the <i>attributeNamePattern</i>. If <i>attributeNamePattern</i> isn't given, all attribute names are returned as a Tcl list.</dd> 
<dt><b></b><b>appendChild</b><b> </b><i>newChild</i><b></b></dt> 
<dd>Appends <i>newChild</i> to the end of the child list of the node.</dd> 
<dt><b></b><b>insertBefore</b><b> </b><i>newChild</i><b> </b><i>refChild</i><b></b></dt> 
<dd>Inserts <i>newChild</i> before the <i>refChild</i> into the list of children of node. If <i>refChild</i> is the empty string, insert <i>newChild</i> at the end of the child nodes list of that node.</dd> 
<dt><b></b><b>replaceChild</b><b> </b><i>newChild</i><b> </b><i>oldChild</i><b></b></dt> 
<dd>Replaces <i>oldChild</i> with <i>newChild</i> in the list of children of that node. The <i>oldChild</i> node will be part of the document fragment list after this operation.</dd> 
<dt><b></b><b>removeChild</b><b> </b><i>child</i><b></b></dt> 
<dd>Removes <i>child</i> from the list of children of that node. <i>child</i> will be part of the document fragment list after this operation.</dd> 
<dt><b></b><b>delete</b><b></b></dt> 
<dd>Deletes the given node and its complete child tree and frees the complete internal memory. The affected nodes are not accessible through the document fragment list.</dd> 
<dt><b></b><b>cloneNode</b><b> </b><b>?-deep?</b><b></b></dt> 
<dd>Clones this node and adds the new create node into the document fragment list. If the <i>-deep</i> option is specified, all descendant nodes are also cloned.</dd> 
<dt><b></b><b>ownerDocument</b><b> </b><b>?domObjVar?</b><b></b></dt> 
<dd>Returns the document object of the document this node belongs to.</dd> 
<dt><b></b><b>find</b><b> </b><i>attrName</i><b> </b><i>attrVal</i><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Finds the node with the attribute name <i>attrName</i>, and attribute value <i>attrVal</i> in the subtree starting the current node.</dd> 
<dt><b></b><b>child</b><b> </b><i>number|all</i><b> </b><b>type</b><b> </b><b>attrName attrValue</b><b></b></dt> 
<dd>(XPointer) child</dd> 
<dt><b></b><b>descendant</b><b> </b><i>number|all</i><b> </b><b>type</b><b> </b><b>attrName attrValue</b><b></b></dt> 
<dd>(XPointer) descendant</dd> 
<dt><b></b><b>ancestor</b><b> </b><i>number|all</i><b> </b><b>type</b><b> </b><b>attrName attrValue</b><b></b></dt> 
<dd>(XPointer) ancestor</dd> 
<dt><b></b><b>fsibling</b><b> </b><i>number|all</i><b> </b><b>type</b><b> </b><b>attrName attrValue</b><b></b></dt> 
<dd>(XPointer) fsibling</dd> 
<dt><b></b><b>psibling</b><b> </b><i>number|all</i><b> </b><b>type</b><b> </b><b>attrName attrValue</b><b></b></dt> 
<dd>(XPointer) psibling</dd> 
<dt><b></b><b>root</b><b> </b><b>objVar</b><b></b></dt> 
<dd>(XPointer) root</dd> 
<dt><b></b><b>text</b><b></b></dt> 
<dd>Returns all text node children of that current node combined, i.e. appended into one string.</dd> 
<dt><b></b><b>target</b><b></b></dt> 
<dd>For a processing instruction node the target part is returned. Otherwise an error is generated.</dd> 
<dt><b></b><b>data</b><b></b></dt> 
<dd>For a processing instruction node the data part is returned. For a text node, comment node or cdata section node the value is returned. Otherwise an error is generated.</dd> 
<dt><b></b><b>prefix</b><b></b></dt> 
<dd>Returns the namespace prefix.</dd> 
<dt><b></b><b>namespaceURI</b><b></b></dt> 
<dd>Returns the namespace URI.</dd> 
<dt><b></b><b>localName</b><b></b></dt> 
<dd>Returns the localName from the tag name of the given node.</dd> 
<dt><b></b><b>selectNodes</b><b> </b><b>?-namespaces prefixUriList?</b><b> </b><b>?-cache &lt;boolean&gt;?</b><b> </b><b>?-list?</b><b> </b><i>xpathQuery</i><b> </b><b>?typeVar?</b><b></b></dt> 

</dl> <p>Returns the result of applying the XPath query <i>xpathQuery</i> to the subtree. This result can be a string/value, a list of strings, a list of nodes or a list of attribute name / value pairs. If <i>typeVar</i> argument is given the result type name is stored into that variable (empty, bool, number, string, nodes, attrnodes or mixed).</p>
<p>The argument <i>xpathQuery</i> has to be a valid XPath 1.0 expression. However there are a few exceptions to that rule. Tcl variable references (in the usual tcl syntax: $varname) may appear in the XPath statement at any position where it is legal according to the rules of the XPath syntax to put an XPath variable. Ignoring the syntax rules of XPath the Tcl variable name may be any legal Tcl var name: local variables, global variables, array entries and so on. The value will always be seen as string literal by the xpath engine. Cast the value explicitly with the according xpath functions (number(), boolean()) to another data type, if needed.</p>
<p>Similar to the way described above to inject literals in a secure way into the XPath expression using tcl variable references there is a syntax to inject element names from tcl variables. At every place where the XPath syntax allows a node test there could be a Tcl variable reference (in any form), just the leading $ replaced with %. This allows one to select nodes with 'strange' (invalid, according to the appropriate XML production rule) node names which may be needed in case of working with JSON data.</p>
<p>The option <i>-namespaces</i> expects a Tcl list with prefix / namespace pairs as argument. If this option is not given, then any namespace prefix within the xpath expression will be first resolved against the list of prefix / namespace pairs set with the selectNodesNamespaces method for the document, the node belongs to. If this fails, then the namespace definitions in scope of the context node will be used to resolve the prefix. If this option is given, any namespace prefix within the xpath expression will be first resolved against that given list (and ignoring the document global prefix / namespace list). If the list binds the same prefix to different namespaces, then the first binding will win. If this fails, then the namespace definitions in scope of the context node will be used to resolve the prefix, as usual.</p>
<p>If the <i>-cache</i> option is used with a true value, then the <i>xpathQuery</i> will be looked up in a document specific cache. If the query is found, then the stored pre-compiled query will be used. If the query isn't found, it will be compiled and stored in the cache, for use in further calls. Please note that the <i>xpathQuery</i> given as string is used as key for the cache. This means, that equal XPath expressions, which differ only in white space are treated as different cache entries. Special care is needed, if the XPath expression includes namespace prefixes or references to Tcl variables. Both namespace prefixes and Tcl variable references will be resolved according to the XML prefix namespace mappings and Tcl variable values at expression compilation time. If the same XPath expression is used later on in a context with other XML prefix namespace mappings or values of the used Tcl variables, make sure to first remove the compiled expression from the cache with the help of the <b>deleteXPathCache</b> method, to force a recompilation. Without using the <i>-cache</i> option such consideration is never needed.</p>
<p>If the <i>-list</i> option is given then the <i>xpathQuery</i> argument is expected to be a Tcl list of XPath queries. Every XPath query in this list other than the last one must return a node set result. Using the context and namespace resolution rules as without the <i>-list</i> option the first query out of the list is run. Every node out of the result set of this query is used as context node for the next XPath query out of the list and so on. It returns the result sets of the last query in the query list concatenated together.</p>
<p>Examples:</p>

 <pre>set paragraphNodes [$node selectNodes {chapter[3]//para[@type='warning' or @type='error'} ]
foreach paragraph $paragraphNodes {
    lappend  values [$paragraph selectNodes attribute::type]
}
set doc [dom parse {&lt;doc xmlns=&quot;http://www.defaultnamespace.org&quot;&gt;&lt;child/&gt;&lt;/doc&gt;}]
set root [$doc documentElement]
set childNodes [$root selectNodes -namespaces {default http://www.defaultnamespace.org} default:child]</pre> <dl> 
<dt><b></b><b>getLine</b><b></b></dt> 
<dd>Returns the line number of that node in the originally parsed XML. The counting starts with 1</dd> 
<dt><b></b><b>getColumn</b><b></b></dt> 
<dd>Returns the column number of that node in the originally parsed XML. The counting starts with 0</dd> 
<dt><b></b><b>getByteIndex</b><b></b></dt> 
<dd>Returns the byte position of that node in the originally parsed XML. The counting starts with 0.</dd> 
<dt><b></b><b>asList</b><b></b></dt> 
<dd>Returns the DOM substree starting from the current node as a nested Tcl list.</dd> 
<dt><b></b><b>asXML</b><b> </b><b>?-indent none/tabs/1..8?</b><b> </b><b>?-channel channelId?</b><b> </b><b>?-escapeNonASCII?</b><b> </b><b>?-doctypeDeclaration &lt;boolean&gt;?</b><b> </b><b>-xmlDeclaration &lt;boolean&gt;?</b><b> </b><b>-encString &lt;string&gt;</b><b> </b><b>?-escapeAllQuot?</b><b> </b><b>?-indentAttrs?</b><b> </b><b>?-nogtescape?</b><b> </b><b>?-noEmptyElementTag?</b><b> </b><b>?-escapeCR?</b><b> </b><b>?-escapeTab?</b><b></b></dt> 

</dl> <p>Returns the DOM substree starting from the current node as the root node of the result as an (optional indented) XML string or sends the output directly to the given channelId.</p>
<p>See the documentation of the</p>
<dl> 
<dt><b>domDoc</b></dt> 
<dd> command method <b>asXML</b> for a detailed description of the arguments.</dd>
</dl> <dl> 
<dt><b></b><b>asCanonicalXML</b><b> </b><b>?-channel channelId?</b><b> </b><b>?-comment?</b><b></b></dt> 

</dl> <p>Returns the DOM tree as canonical XML string according to the &quot;Canonical XML Version 1.0 W3C Recommendation 15 March 2001&quot; or sends the output directly to the given channelId.</p>
<p>See the documentation of the</p>
<dl> 
<dt><b>domDoc</b></dt> 
<dd> command method <b>asCanonicalXML</b> for a detailed description of the arguments.</dd>
</dl> <dl> 
<dt><b></b><b>asHTML</b><b> </b><b>?-channel channelId?</b><b> </b><b>b?-escapeNonASCII?</b><b> </b><b>?-htmlEntities?</b><b> </b><b>?-doctypeDeclaration &lt;boolean&gt;?</b><b> </b><b>?-breakLines?</b><b> </b><b>?-onlyContents?</b><b></b></dt> 

</dl> <p>Returns the DOM substree starting from the current node as the root node of the result serialized according to HTML rules (HTML elements are recognized regardless of case, without end tags for empty HTML elements etc.), as string or sends the output directly to the given channelId.</p>
<p>See the documentation of the</p>
<dl> 
<dt><b>domDoc</b></dt> 
<dd> method <b>asHTML</b> for a detailed description of the arguments.</dd>
</dl> <dl> 
<dt><b></b><b>asText</b><b></b></dt> 
<dd>For ELEMENT_NODEs, the asText method outputs the string-value of every text node descendant of node in document order without any escaping. For every other node type, this method outputs the XPath string value of that node.</dd> 
<dt><b></b><b>asJSON</b><b> </b><b>?-indent none/0..8?</b><b> </b><b>?-channel channelId?</b><b></b></dt> 

</dl> <p>The asJSON method serializes the subtree starting with the node the method was called on into a valid JSON data string.</p>
<p>See the documentation of the</p>
<dl> 
<dt><b>domDoc</b></dt> 
<dd> method <b>asJSON</b> for a detailed description of the method</dd>
</dl> <dl> 
<dt><b></b><b>asTclValue</b><b> </b><b>?typevariable?</b><b></b></dt> 

</dl> <p>In case the subtree starting with the node the method was called on includes JSON type information this method returns the JSON data as nested Tcl data structure.</p>
<p>See the documentation of the</p>
<dl> 
<dt><b>domDoc</b></dt> 
<dd> method <b>asTclValue</b> for a detailed description of the method</dd>
</dl> <dl> 
<dt><b></b><b>appendFromList</b><b> </b><i>list</i><b></b></dt> 
<dd>Parses <i>list</i> , creates an according DOM subtree and appends this subtree to the current node.</dd> 
<dt><b></b><b>appendFromScript</b><b> </b><i>tclScript</i><b></b></dt> 
<dd>Appends the nodes created in the <i>tclScript</i> by Tcl functions, which have been built using <i>dom createNodeCmd</i>, to the given node.</dd> 
<dt><b></b><b>insertBeforeFromScript</b><b> </b><i>tclScript</i><b> </b><i>refChild</i><b></b></dt> 
<dd>Inserts the nodes created in the <i>tclScript</i> by Tcl functions, which have been built using <i>dom createNodeCmd</i>, before the <i>refChild</i> into the list of children of node. If <i>refChild</i> is the empty string, the new nodes will be appended.</dd> 
<dt><b></b><b>appendXML</b><b> </b><i>XMLstring</i><b></b></dt> 
<dd>Parses <i>XMLstring</i>, creates an according DOM subtree and appends this subtree to the current node.</dd> 
<dt><b></b><b>simpleTranslate</b><b> </b><i>outputVar</i><b> </b><i>specifications</i><b></b></dt> 
<dd>Translates the subtree starting at the object node according to the specifications in <i>specifications</i> and outputs the result in the variable <i>outputVar</i> . The translation is very similar to Cost Simple mode.</dd> 
<dt><b></b><b>toXPath</b><b> </b><i>?-legacy?</i><b></b></dt> 
<dd>Returns an XPath, which exactly addresses the given node in its document. This XPath is only valid as there are no changes to DOM tree made later one. With the -legacy option, other XPath expressions are returned, which doesn't work in all cases.</dd> 
<dt><b></b><b>getBaseURI</b><b></b></dt> 
<dd>Returns the baseURI of the node. This method is deprecated in favor of the <i>baseURI</i> method.</dd> 
<dt><b></b><b>baseURI</b><b> </b><i>?URI?</i><b></b></dt> 
<dd>Returns the present baseURI of the node. If the optional argument URI is given, it sets the base URI of the node and of all of its child nodes out of the same entity as node to the given URI.</dd> 
<dt><b></b><b>disableOutputEscaping</b><b> </b><i>?boolean?</i><b></b></dt> 
<dd>This method works only for text nodes; for every other node it returns error. Without the optional argument it returns, if disabling output escaping is on. The return value 0 means, the characters of the text node will be escaped, to generate valid XML, if serialized. This is the default for every parsed or created text node (with the exception of that text nodes in a result tree of an XSLT transformation, for which disabling output escaping was requested explicitly in the stylesheet). The return value 1 means, that output escaping is disabled for this text node. If such a text node is serialized (with asXML or asHTML), it is literally written, without escaping of the special XML characters. If the optional boolean value <i>boolean</i> is given, the flag is set accordingly. You should not set this flag to 1 until you really know what you do.</dd> 
<dt><b></b><b>precedes</b><b> </b><i>refnode</i><b></b></dt> 
<dd>Compares the relative order of the node and <i>refnode</i>. Both nodes must be part of the same documents and not out of the fragment list of the document. Returns true if node is in document order (in the sense of the XPath 1.0 recommendation) before <i>refnode</i>, and false otherwise.</dd> 
<dt><b></b><b>normalize</b><b> </b><i>?-forXPath?</i><b></b></dt> 
<dd>Puts all Text nodes in the full depth of the sub-tree underneath this Node into a &quot;normal&quot; form where only structure (e.g., elements, comments, processing instructions and CDATA sections) separates Text nodes, i.e., there are neither adjacent Text nodes nor empty Text nodes. If the option <i>-forXPath</i> is given, all CDATA sections in the nodes are converted to text nodes, as a first step before the normalization.</dd> 
<dt><b></b><b>xslt</b><b> </b><b>?-parameters parameterList?</b><b> </b><b>?-ignoreUndeclaredParameters?</b><b> </b><b>?-maxApplyDepth int?</b><b> </b><b>?-xsltmessagecmd script?</b><b> </b><i>stylesheet</i><b> </b><i>?outputVar?</i><b></b></dt> 
<dd>Applies an XSLT transformation on the document using the XSLT <i>stylesheet</i> (given as domDoc). Returns a document object containing the result document of that transformation and stores it in the optional <i>outputVar</i>.</dd>
</dl> <p>The optional <i>-parameters</i> option sets top level &lt;xsl:param&gt; to string values. The <i>parameterList</i> has to be a Tcl list consisting of parameter name and value pairs.</p>
<p>If the option <i>-ignoreUndeclaredParameters</i> is given, then parameter names in the <i>parameterList</i> given to the <i>-parameters</i> options that are not declared as top-level parameters in the stylesheet are silently ignored. Without this option, an error is raised if the user tries to set a top-level parameter which is not declared in the stylesheet.</p>
<p>The option <i>-maxApplyDepth</i> expects a positive integer as argument. By default, the XSLT engine allows XSLT templates to nest up to 3000 levels (and raises error if they nest deeper). This limit can be set by the <i>-maxApplyDepth</i> option.</p>
<p>The <i>-xsltmessagecmd</i> option sets a callback for xslt:message elements in the stylesheet. The actual command consists of the script, given as argument to the option, appended with the XML Fragment from instantiating the xsl:message element content as string (as if the XPath string() function would have been applied to the XML Fragment) and a flag, which indicates whether the xsl:message has an attribute &quot;terminate&quot; with the value &quot;yes&quot;. If the called script returns anything else then TCL_OK then the XSLT transformation will be aborted, returning error. If the called script returns -code break the error message is empty, otherwise the result code is reported. In case of terminated transformation the outputVar, if given, is set to the empty string.</p> <dl> 
<dt><b></b><i>@attrName</i><b></b></dt> 
<dd>Returns the value of the attribute <i>attrName</i>. Short cut for <i>getAttribute</i>.</dd> 
<dt><b></b><b>jsonType</b><b> </b><i>?(OBJECT|ARRAY|NONE)|(STRING|NUMBER|TRUE|FALSE|NULL|NONE)?</i><b></b></dt> 
<dd>Only element and text nodes may have a JSON type and only this types of nodes support the <i>jsonType</i> method; the other node types return error if called with this method. Returns the jsonType of the node. If the optional argument is given, the JSON type of the node is set to the given type and returned. Valid type arguments for element nodes are OBJECT, ARRAY and NONE. Valid type arguments for text nodes are STRING, NUMBER, TRUE, FALSE, NULL and NONE.</dd>
</dl>
<p>Otherwise, if an unknown method name is given, the command with the same name as the given method within the namespace <b>::dom::domNode</b> is tried to be executed. This allows quick method additions on Tcl level.</p> <h2>SEE ALSO</h2>
<p>dom, domDoc</p> <h2>KEYWORDS</h2>
<p>XML, DOM, document, node, parsing</p>
