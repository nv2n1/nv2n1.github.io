---
title: "domDoc(3)"
name: "domdoc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-domdoc/"
description: "domDoc – Manipulates an instance of a DOM document object"
---

<p>domDoc – Manipulates an instance of a DOM document object</p> <h2>SYNOPSIS</h2>
<pre><code>domDocObjCmd method ?arg arg ...?
</code></pre><h2>DESCRIPTION</h2>
<p>This command manipulates one particular instance of a document object. <i>method</i> indicates a specific method of the document class. These methods should closely conform to the W3C recommendation &quot;Document Object Model (Core) Level 1&quot; (http://www.w3.org/TR/REC-DOM-Level-1/level-one-core.html). Look at these documents for a deeper understanding of the functionality.</p>
<p>The valid methods are:</p>
<dl> 
<dt><b></b><b>documentElement</b><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Returns the top most element in the document (the root element).</dd> 
<dt><b></b><b>getElementsByTagName</b><b> </b><i>name</i><b></b></dt> 
<dd>Returns a list of all elements in the document matching (glob style) <i>name</i>.</dd> 
<dt><b></b><b>getElementsByTagNameNS</b><b> </b><i>uri</i><b> </b><i>localname</i><b></b></dt> 
<dd> Returns a list of all elements in the subtree matching (glob style) <i>localname</i> and having the given namespace <i>uri</i>.</dd> 
<dt><b></b><b>createElement</b><b> </b><i>tagName</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates (allocates) a new element node with node name <i>tagName</i>, append it to the hidden fragment list in the document object and returns the node object. If <i>objVar</i> is given the new node object is stored in this variable.</dd> 
<dt><b></b><b>createElementNS</b><b> </b><i>url</i><b> </b><i>tagName</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates (allocates) a new element node within a namespace having <i>uri</i> as the URI and node name <i>tagName</i>, which could include the namespace prefix, append it to the hidden fragment list in the document object and returns the node object. If <i>objVar</i> is given the new node object is stored in this variable.</dd> 
<dt><b></b><b>createTextNode</b><b> </b><i>text</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates (allocates) a new text node with node value <i>text</i>, appends it to the hidden fragment list in the document object and returns the node object. If <i>objVar</i> is given, the new node object is stored in this variable.</dd> 
<dt><b></b><b>createComment</b><b> </b><i>text</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates (allocates) a new comment node with value <i>text</i>, appends it to the hidden fragment list in the document object and returns the node object. If <i>objVar</i> is given, the new comment node object is stored in this variable.</dd> 
<dt><b></b><b>createCDATASection</b><b> </b><i>data</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates (allocates) a new CDATA node with node value <i>data</i>, appends it to the hidden fragment list in the document object and returns the node object. If <i>objVar</i> is given, the new node object is stored in this variable.</dd> 
<dt><b></b><b>createProcessingInstruction</b><b> </b><i>target</i><b> </b><i>data</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates a process instruction, appends it to the hidden fragment list in the document object and returns the node object. If <i>objVar</i> is given, the new node object is stored in this variable.</dd> 
<dt><b></b><b>delete</b><b></b></dt> 
<dd>Explicitly deletes the document, including the associated Tcl object commands (for nodes, fragment/new nodes, the document object itself) and the underlying DOM tree.</dd> 
<dt><b></b><b>getDefaultOutputMethod</b><b></b></dt> 
<dd>Returns the default output method of the document. This is usually a result of a XSLT transformation.</dd> 
<dt><b></b><b>asXML</b><b> </b><b>?-indent none/tabs/1..8?</b><b> </b><b>?-channel channelId?</b><b> </b><b>?-escapeNonASCII?</b><b> </b><b>?-doctypeDeclaration &lt;boolean&gt;?</b><b> </b><b>-xmlDeclaration &lt;boolean&gt;?</b><b> </b><b>-encString &lt;string&gt;</b><b> </b><b>?-escapeAllQuot?</b><b> </b><b>?-indentAttrs?</b><b> </b><b>?-nogtescape?</b><b> </b><b>?-noEmptyElementTag?</b><b> </b><b>?-escapeCR?</b><b> </b><b>?-escapeTab?</b><b></b></dt> 

</dl> <p>Returns the DOM tree as an (optional indented) XML string or sends the output directly to the given channelId.</p>
<p>The -indent option requires &quot;no&quot;, &quot;none&quot;, &quot;tabs&quot; or a natural number betwenn 0 and 8, both included, as value. With the values &quot;no&quot; or &quot;none&quot; no additional white space outside of markup will be added to the serialization. I. Otherwise, it's a &quot;pretty-print&quot; serialization, due to inserting white space between end and the next start tag according to the nesting level. The level indentation wide is given with the number. If the value is &quot;tabs&quot;, then indentation is done with tabs, one tab per level.</p>
<p>If the option <i>-escapeNonASCII</i> is given, every non 7 bit ASCII character in attribute values or element PCDATA content will be escaped as character reference in decimal representation.</p>
<p>The flag <i>-doctypeDeclaration</i> determines whether there will be a DOCTYPE declaration emitted before the first node of the document. The default is not to emit it. The DOCTYPE name will always be the element name of the document element. An external entity declaration of the external subset is only emitted if the document has a system identifier.</p>
<p>The flag <i>-xmlDeclaration</i> determines whether there will be an XML Declaration and a newline emitted before anything else. The default is not to emit one. If this flag is given with a true argument then</p>
<p><i>-encString</i> sets the encoding value in the XML Declaration. Otherwise this option is ignored. Please note that this option just enhances the string representation of the generated XML Declaration with an encoding information string, nothing more. It's up to the user to handle encoding in case of writing to a channel or reparsing.</p>
<p>If the option <i>-escapeAllQuot</i> is given, quotation marks will be escaped with &amp;quot; even in text content of elements.</p>
<p>If the option <i>-indentAttrs</i> is given, then attributes will each be separated with newlines and indented to the same level as the parent node plus the value given as argument to <i>-indentAttrs</i> (0..8).</p>
<p>If the option <i>-nogtescape</i> is given then the character '&gt;' won't get escaped in attribute values and text content of elements. The default is to escape this character.</p>
<p>If the option <i>-noEmptyElementTag</i> is given then no empty tag syntax will be used. Instead, if an element has empty content it will be serialized with an element start tag and an immediately following element end tag.</p>
<p>If the option <i>-escapeCR</i> is given then the character '\r' will be escaped as character reference in attribute values and text content of elements. The default is to not do this.</p>
<p>If the option <i>-escapeTab</i> is given then the character '\t' will be escaped as character reference in attribute values and text content of elements. The default is to not do this.</p> <dl> 
<dt><b></b><b>asCanonicalXML</b><b> </b><b>?-channel channelId?</b><b> </b><b>?-comments &lt;boolean&gt;?</b><b></b></dt> 

</dl> <p>Returns the DOM tree as canonical XML string according to the &quot;Canonical XML Version 1.0 W3C Recommendation 15 March 2001&quot; or sends the output directly to the given channelId.</p>
<p>If the goal is to get a canonical XML serialization of the XML file from which the DOM tree was parsed there are a few prerequisites. The XML data must be parsed with the <i>-keepEmpties</i> option. If the XML data includes a DTD which defines attribute defaults or external parsed entity references it is necessary to use the expat parser (not the <i>-simple</i> one). For any supported Tcl version lesser then 9.0 if the XML data includes characters outside the BMP a Tcl build with TCL_UTF_MAX defined to 6 (and a tDOM build with this Tcl) is necessary.</p>
<p>If the -channel option is given then the output is send directly to the Tcl channel given as argument. It is the up to the caller to ensure that the channel is correctly fconfigured. If this option is not given then the command returns the serialization as string.</p>
<p>If the option <i>-comments</i> is given with a true value then the serialization includes comments according to the rules of the recommendation. If the value is false or this option is omitted then comments are removed from the serialization.</p> <dl> 
<dt><b></b><b>asHTML</b><b> </b><b>?-channel channelId?</b><b> </b><b>?-escapeNonASCII?</b><b> </b><b>?-htmlEntities?</b><b> </b><b>?-doctypeDeclaration &lt;boolean&gt;?</b><b> </b><b>?-breakLines?</b><b> </b><b>?-onlyContents?</b><b></b></dt> 

</dl> <p>Returns the DOM tree serialized according to HTML rules (HTML elements are recognized regardless of case, without end tags for empty HTML elements etc.) as string or sends the output directly to the given channelId.</p>
<p>If the option <i>-escapeNonASCII</i> is given, every non 7 bit ASCII character in attribute values or element PCDATA content will be escaped as character reference in decimal representation.</p>
<p>If the option <i>-htmlEntities</i> is given, a character or a pair of characters is written using its HTML 5 character entity reference, if it has one. Some HTML 5 character entity references encode the same character or code points. From the possible entity names the shortest is choosen. If there are more than one shortest name and this names differ only in case then the lowercase alternative is choosen. Otherwise frist name in lexical ASCII order is choosen. There is one HTML5 entitiy (ThickSpace), which escapes two characters for which the first and the second character have an entity name by itself. If the two characters are to be serialized then the one two-characters entity ThickSpace will be choosen.</p>
<p>If the option <i>-breakLines</i> is given the serialization outputs &quot;\n&gt;&quot; instead of &quot;&gt;&quot; for the opening tags of elements.</p>
<p>If the option <i>-onlyContents</i> is given only all child nodes are serialized. This option is ignored by document nodes.</p>
<p>If the flag <i>-doctypeDeclaration</i> is given there will be a DOCTYPE declaration emitted before the first node of the document. The default is, to do not. The DOCTYPE name will always be the element name of the document element without case normalization. An external entity declaration of the external subset is only emitted, if the document has a system identifier. The doctype declaration will be written from the available information, without check, if this is a known (w3c) HTML version information or if the document confirms to the given HTML version. All nodes types other than document nodes ignore this option.</p> <dl> 
<dt><b></b><b>asText</b><b></b></dt> 
<dd>The asText method returns the tree by serializing the string-value of every text node in document order without any escaping. In effect, this is what the xslt output method &quot;text&quot; (XSLT 1.0 recommendation, section 16.3) does.</dd> 
<dt><b></b><b>asJSON</b><b> </b><b>?-indent none/0..8?</b><b> </b><b>?-channel channelId?</b><b></b></dt> 

</dl> <p>The asJSON method serializes the tree into a valid JSON data string. In general, this may be a lossy serialization. For this serialization all comment, character data sections and processing instruction nodes, all attributes and all XML namespaces are ignored. Only element and text nodes may be reflected in the generated JSON serialization. Appropriate JSON data type information of a node will be respected.</p>
<p>If an element node has the JSON type OBJECT, then every element node child of this element will be serialized as member of that object, with the node name of the child as the member name and the relevant children of that child as the value. Every other child nodes will be ignored.</p>
<p>If an element node has the JSON type ARRAY, then the text and element node children of that element node are serialized as the consecutive values of the array. Element node children of an ARRAY element will be container nodes for nested ARRAY or OBJECT values.</p>
<p>Text nodes with the JSON types TRUE, FALSE or NULL will be serialized to the corresponding JSON token without looking at the value of the text node. A text node without JSON type will always be serialized as a JSON string token. A text node with JSON type NUMBER will be serialized as JSON number token if the text node value is in fact a valid JSON number and as a JSON string if not.</p>
<p>If an element node doesn't has a JSON type then the serialization of its children is determined by the following rules:</p>
<p>Only text and element node child are relevant. If the element node to serialize is the member of a JSON object and there is no relevant child node the value of that member will be an empty JSON string. If the only relevant child node of this element node is a text node then the JSON value of that text node will be the value of the object member. If the element has more than one relevant child nodes and the first one is a text node then the relevant children will be serialized as JSON array. If the only relevant child node is an element node or the first relevant child is an element node and the node name of that only or first relevant child isn't equal to the array container node name all element node children will be serialized as the members of a JSON object (while ignoring any intermixed text nodes). If the only or first relevant child is an element node and the node name of this child is equal to the array container element name then all relevant children will be serialized as the values of a JSON array.</p>
<p>If the element to serialize is a value of a JSON array and the node name of this element isn't equal to the array container node name that element will be seen as a container node for a JSON object and all element node children will be serialized as the members of that array while ignoring any text node children. If the element to serialize is a value of a JSON array and the node name of this element is equal to the array container node name, all relevant children will be serialized as JSON array.</p>
<p>If the <i>-channel</i> option is given the serialization isn't returned as string but send directly to the channel, given as argument to the option.</p>
<p>If the <i>-indent</i> option is given and the argument given to this option isn't &quot;none&quot; then the returned JSON string is &quot;pretty-printed&quot;. The numeric argument to this option defines the number of spaces for any indentation level. The default is to not emit any additional white space.</p> <dl> 
<dt><b></b><b>asTclValue</b><b> </b><b>?typevariable?</b><b></b></dt> 

</dl> <p>In case the DOM tree includes JSON type information this method returns the JSON data as nested Tcl data structure.</p>
<p>The returned value may be a Tcl dict, a Tcl list or a string. If the optional argument <i>typevariable</i> is given then the variable with that name is set to the value <i>dict</i>, <i>list</i> or <i>string</i> respectively to signal the type of the result.</p>
<p>A JSON object is returned as Tcl dict, a JSON array is returned as list and JSON strings and numbers as well as the symbolic JSON values null, true and false are returned as string (with the strings null, true and false for the respectively JSON symbol). The value of a member of a JSON object may be also a Tcl dict, or a Tcl list or a string and the elements of a JSON array list may be a Tcl dict or a Tcl list or a string.</p> <dl> 
<dt><b></b><b>asTypedList</b><b></b></dt> 

</dl> <p>In case the DOM tree includes JSON type information this method returns the JSON data as a nested Tcl list.</p>
<p>The first element of every of this lists describes the type of the value. The types are: OBJECT, ARRAY, STRING, NUMBER, TRUE, FALSE or NULL.</p>
<p>If the type is NUMBER or STRING, then the second (and last) element is the value. If the type is NULL, TRUE or FALSE the list does not have any other elements.</p>
<p>If the type is OBJECT the second value will be a Tcl list of property name and value pairs, which means the second element could be used as dict. The value will be a Tcl list build by the rules of the <i>asTypedList</i> method.</p>
<p>If the type is ARRAY the second value will be a Tcl list of the JSON array values, each one build by the rules of the <i>asTypedList</i> method.</p> <dl> 
<dt><b></b><b>publicId</b><b> </b><i>?publicId?</i><b></b></dt> 
<dd>Returns the public identifier of the doctype declaration of the document, if there is one, otherwise the empty string. If there is a value given to the method, the public identifier of the document is set to this value.</dd> 
<dt><b></b><b>systemId</b><b> </b><i>?systemId?</i><b></b></dt> 
<dd>Returns the system identifier of the doctype declaration of the document, if there is one, otherwise the empty string. If there is a value given to the method, the system identifier of the document is set to this value.</dd> 
<dt><b></b><b>internalSubset</b><b> </b><i>?internalSubset?</i><b></b></dt> 
<dd>Returns the internal subset of the doctype declaration of the document, if there is one, otherwise the empty string. If there is a value given to the method, the internal subset of the document is set to this value. Note that none of the parsing methods preserve the internal subset of a document; a freshly parsed document will always have an empty internal subset. Also note that the method doesn't do any syntactical check on a given internal subset.</dd> 
<dt><b></b><b>cdataSectionElements</b><b> </b><i>(?URI:?localname|*) ?&lt;boolean&gt;?</i><b></b></dt> 
<dd>This method allows one to control for which element nodes the text node children will be serialized as CDATA sections (this affects only serialization with the asXML method, no text node is altered in any way by this method). IF the method is called with an element name as first argument and a boolean with value true as second argument, every text node child of every element node in the document with the same name as the first argument will be serialized as CDATA section. If the second argument is a boolean with value false, all text nodes of all elements with the same name as the first argument will be serialized as usual. Namespaced element names have to be given in the form namespace_URI:localname, not in the otherwise usual prefix:localname form. With two arguments called, the method returns the used boolean value. If the method is called with only an element name, it will return a boolean value, indicating that the text node children of all elements with that name in the document will be serialized as CDATA section elements (return value 1) or not (return value 0). If the method is called with only one argument and that argument is an asterisk ('*'), then the method returns an unordered list of all element names of the document, for which the text node children will be serialized as CDATA section nodes.</dd> 
<dt><b></b><b>selectNodesNamespaces</b><b> </b><b>?prefixUriList?</b><b></b></dt> 
<dd>This method gives control to a document global prefix to namespace URI mapping, which will be used for selectNodes method calls (on document as well as on all nodes, which belongs to the document) if it is not overwritten by using the -namespaces option of the selectNodes method. Any namespace prefix within an xpath expression will be first resolved against this list. If the list binds the same prefix to different namespaces, then the first binding will win. If a prefix could not resolved against the document global prefix / namespaces list, then the namespace definitions in scope of the context node will be used to resolve the prefix, as usual. If the optional argument <i>prefixUriList</i> is given, then the global prefix / namespace list is set to this list and returns it. Without the optional argument the method returns the current list. The default is the empty list.</dd> 
<dt><b></b><b>xslt</b><b> </b><b>?-parameters parameterList?</b><b> </b><b>?-ignoreUndeclaredParameters?</b><b> </b><b>?-maxApplyDepth int?</b><b> </b><b>?-xsltmessagecmd script?</b><b> </b><i>stylesheet</i><b> </b><i>?outputVar?</i><b></b></dt> 
<dd>Applies an XSLT transformation on the whole document of the node object using the XSLT <i>stylesheet</i> (given as domDoc). Returns a document object containing the result document of the transformation and stores that document object in the optional <i>outputVar</i>, if that was given.</dd>
</dl> <p>The optional <i>-parameters</i> option sets top level &lt;xsl:param&gt; to string values. The <i>parameterList</i> has to be a tcl list consisting of parameter name and value pairs.</p>
<p>If the option <i>-ignoreUndeclaredParameters</i> is given, then parameter names in the <i>parameterList</i> given to the <i>-parameters</i> options that are not declared as top-level parameters in the stylesheet are silently ignored. Without this option, an error is raised if the user tries to set a top-level parameter that is not declared in the stylesheet.</p>
<p>The option <i>-maxApplyDepth</i> expects a positiv integer as argument. By default, the XSLT engine allows XSLT templates to nest up to 3000 levels (and raises error if they nest deeper). This limit can be set by the <i>-maxApplyDepth</i> option.</p>
<p>The <i>-xsltmessagecmd</i> option sets a callback for xslt:message elements in the stylesheet. The actual command consists of the script, given as argument to the option, appended with the XML Fragment from instantiating the xsl:message element content as string (as if the XPath string() function would have been applied to the XML Fragment) and a flag, which indicates, if the xsl:message has an attribute &quot;terminate&quot; with the value &quot;yes&quot;. If the called script returns anything else then TCL_OK then the XSLT transformation will be aborted, returning error. If the called script returns -code break, the error message is empty, otherwise the result code is reported. In case of terminated transformation, the outputVar, if given, is set to the empty string.</p> <dl> 
<dt><b></b><b>toXSLTcmd</b><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>If the DOM tree represents a valid XSLT stylesheet, this method transforms the DOM tree into an XSLT command, otherwise it returns error. The created xsltCmd is returned and stored in the <i>objVar</i>, if a var name was given. A successful transformation of the DOM tree to an xsltCmd removes the domDoc cmd and all nodeCmds of the document.</dd>
</dl> <p>The syntax of the created xsltCmd is:</p>

 <pre><b>xsltCmd</b> <b>method</b> <b>?arg ...?</b>
</pre> <p>The valid methods are:</p>
<dl> 
<dt><b></b><b>transform</b><b> </b><b>?-parameters parameterList?</b><b> </b><b>?-ignoreUndeclaredParameters?</b><b> </b><b>?-maxApplyDepth int?</b><b> </b><b>?-xsltmessagecmd script?</b><b> </b><i>domDoc</i><b> </b><i>?outputVar?</i><b></b></dt> 
<dd>Applies XSLT transformation on the document <i>domDoc</i>. Returns a document object containing the result document of that transformation and stores it in the optional <i>outputVar</i>.</dd>
</dl> <p>The optional <i>-parameters</i> option sets top level &lt;xsl:param&gt; to string values. The <i>parameterList</i> has to be a tcl list consisting of parameter name and value pairs.</p>
<p>If the option <i>-ignoreUndeclaredParameters</i> is given, then parameter names in the <i>parameterList</i> given to the <i>-parameters</i> options that are not declared as top-level parameters in the stylesheet are silently ignored. Without this option, an error is raised if the user tries to set a top-level parameter, which is not declared in the stylesheet.</p>
<p>The option <i>-maxApplyDepth</i> expects a positiv integer as argument. By default, the XSLT engine allows XSLT templates to nest up to 3000 levels (and raises error if they nest deeper). This limit can be set by the <i>-maxApplyDepth</i> option.</p>
<p>The <i>-xsltmessagecmd</i> option sets a callback for xslt:message elements in the stylesheet. The actual command consists of the script, given as argument to the option, appended with the XML Fragment from instantiating the xsl:message element content as string (as if the XPath string() function would have been applied to the XML Fragment) and a flag, which indicates, if the xsl:message has an attribute &quot;terminate&quot; with the value &quot;yes&quot;.</p> <dl> 
<dt><b></b><b>delete</b><b></b></dt> 
<dd>Deletes the xsltCmd and cleans up all used recourses</dd>
</dl>
<p>If the first argument to an xsltCmd is a domDoc or starts with a &quot;-&quot;, then the command is processed in the same way as <i>&lt;xsltCmd&gt; transform</i>.</p> <dl> 
<dt><b></b><b>normalize</b><b> </b><i>?-forXPath?</i><b></b></dt> 
<dd>Puts all text nodes in the document into a &quot;normal&quot; form where only structure (e.g., elements, comments, processing instructions and CDATA sections) separates text nodes, i.e., there are neither adjacent text nodes nor empty text nodes. If the option <i>-forXPath</i> is given, all CDATA sections in the nodes are converted to text nodes, as a first step before the normalization.</dd> 
<dt><b></b><b>nodeType</b><b></b></dt> 
<dd>Returns the node type of the document node. This is always DOCUMENT_NODE.</dd> 
<dt><b></b><b>getElementById</b><b> </b><i>id</i><b></b></dt> 
<dd>Returns the node having a id attribute with value <i>id</i> or the empty string, if no node has an id attribute with that value.</dd> 
<dt><b></b><b>firstChild</b><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Returns the first top level node of the document.</dd> 
<dt><b></b><b>lastChild</b><b> </b><b>?objVar?</b><b></b></dt> 
<dd>Returns the last top level node of the document.</dd> 
<dt><b></b><b>appendChild</b><b> </b><i>newChild</i><b></b></dt> 
<dd>Append <i>newChild</i> to the end of the list of top level nodes of the document.</dd> 
<dt><b></b><b>removeChild</b><b> </b><i>child</i><b></b></dt> 
<dd>Removes <i>child</i> from the list of top level nodes of the document. <i>child</i> will be part of the document fragment list after this operation. It is not physically deleted.</dd> 
<dt><b></b><b>hasChildNodes</b><b></b></dt> 
<dd>Returns 1 if the document has any nodes in the tree. Otherwise 0 is returned.</dd> 
<dt><b></b><b>childNodes</b><b></b></dt> 
<dd>Returns a list of the top level nodes of the document.</dd> 
<dt><b></b><b>ownerDocument</b><b> </b><b>?domObjVar?</b><b></b></dt> 
<dd>Returns the document itself.</dd> 
<dt><b></b><b>insertBefore</b><b> </b><i>newChild</i><b> </b><i>refChild</i><b></b></dt> 
<dd>Insert <i>newChild</i> before the <i>refChild</i> into the list of top level nodes of the document. If <i>refChild</i> is the empty string, inserts <i>newChild</i> at the end of the top level nodes.</dd> 
<dt><b></b><b>replaceChild</b><b> </b><i>newChild</i><b> </b><i>oldChild</i><b></b></dt> 
<dd>Replaces <i>oldChild</i> with <i>newChild</i> in the list of children of that node. The <i>oldChild</i> node will be part of the document fragment list after this operation.</dd> 
<dt><b></b><b>appendFromList</b><b> </b><i>list</i><b></b></dt> 
<dd>Parses <i>list</i> , creates an according DOM subtree and appends this subtree at the end of the current list of top level nodes of the document.</dd> 
<dt><b></b><b>appendXML</b><b> </b><i>XMLstring</i><b></b></dt> 
<dd>Parses <i>XMLstring</i>, creates an according DOM subtree and appends this subtree at the end of the current list of top level nodes of the document.</dd> 
<dt><b></b><b>selectNodes</b><b> </b><b>?-namespaces prefixUriList?</b><b> </b><b>?-cache &lt;boolean&gt;?</b><b> </b><b>?-list?</b><b> </b><i>xpathQuery</i><b> </b><b>?typeVar?</b><b></b></dt> 

</dl> <p>Returns the result of applying the XPath query <i>xpathQuery</i> to the document. The context node of the query is the root node in the sense of the XPath recommendation (not the document element). The result can be a string/value, a list of strings, a list of nodes or a list of attribute name / value pairs. If <i>typeVar</i> is given the result type name is stored into that variable (empty, bool, number, string, nodes, attrnodes or mixed).</p>
<p>See the documentation of the of the</p>
<dl> 
<dt><b>domNode</b></dt> 
<dd> command method <b>selectNodes</b> for a detailed description of the arguments.</dd>
</dl> <dl> 
<dt><b></b><b>baseURI</b><b> </b><i>?URI?</i><b></b></dt> 
<dd>Returns the present baseURI of the document. If the optional argument URI is given, sets the base URI of the document to the given URI.</dd> 
<dt><b></b><b>appendFromScript</b><b> </b><i>tclScript</i><b></b></dt> 
<dd>Appends the nodes created by the <i>tclScript</i> by Tcl functions, which have been built using <i>dom createNodeCmd</i>, at the end of the current list of top level nodes of the document.</dd> 
<dt><b></b><b>insertBeforeFromScript</b><b> </b><i>tclScript</i><b> </b><i>refChild</i><b></b></dt> 
<dd>Inserts the nodes created in the <i>tclScript</i> by Tcl functions, which have been built using <i>dom</i> <i>createNodeCmd</i>, before the <i>refChild</i> into to the list of top level nodes of the document. If <i>refChild</i> is the empty string, the new nodes will be appended.</dd> 
<dt><b></b><b>deleteXPathCache</b><b> </b><i>?xpathQuery?</i><b></b></dt> 
<dd>If called without the optional argument, all cached XPath expressions of the document are freed. If called with the optional argument <i>xpathQuery</i>, this single XPath query will be removed from the cache, if it is there. The method always returns an empty string.</dd>
</dl>
<p>Otherwise, if an unknown method name is given, the command with the same name as the given method within the namespace <b>::dom::domDoc</b> is tried to be executed. This allows quick method additions on Tcl level.</p>
<p>Newly created nodes are appended to a hidden fragment list. If they are not moved into the tree they are automatically deleted as soon as the whole document gets deleted.</p> <h2>SEE ALSO</h2>
<p>dom, domNode</p> <h2>KEYWORDS</h2>
<p>DOM node creation, document element</p>
