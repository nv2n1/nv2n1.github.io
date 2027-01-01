---
title: "dom(3)"
name: "dom"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dom/"
description: "dom – Create an in-memory DOM tree from XML"
---

<p>dom – Create an in-memory DOM tree from XML</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdom
dom method ?arg arg ...?
</code></pre><h2>DESCRIPTION</h2>
<p>This command provides the creation of DOM trees in memory. In the usual case a string containing a XML information is parsed and converted into a DOM tree. Other possible parse input may be HTML or JSON. The <i>method</i> indicates a specific subcommand.</p>
<p>The valid methods are:</p>
<dl> 
<dt><b></b><b>dom</b><b> </b><b>parse</b><b> ?</b><i>options</i><b>? ?</b><i>data</i><b>?</b></dt> 
<dd>Parses the XML information and builds up the DOM tree in memory providing a Tcl object command to this DOM document object. Example:   </dd>
</dl> <pre>dom parse $xml doc
$doc documentElement root</pre> <p>parses the XML in the variable xml, creates the DOM tree in memory, make a reference to the document object, visible in Tcl as a document object command, and assigns this new object name to the variable doc. When doc gets freed, the DOM tree and the associated Tcl command object (document and all node objects) are freed automatically.</p>

 <pre>set document [dom parse $xml]
set root     [$document documentElement]</pre> <p>parses the XML in the variable xml, creates the DOM tree in memory, make a reference to the document object, visible in Tcl as a document object command, and returns this new object name, which is then stored in <i>document</i>. To free the underlying DOM tree and the associative Tcl object commands (document + nodes + fragment nodes) the document object command has to be explicitly deleted by:</p>

 <pre>$document delete
</pre>
<p>or</p>
<pre>rename $document &quot;&quot;</pre> <p>The valid options are:</p>
<dl> 
<dt><b>-simple</b></dt> 
<dd>If <i>-simple</i> is specified, a simple but fast parser is used (conforms not fully to XML recommendation). That should double parsing and DOM generation speed. The encoding of the data is not transformed inside the parser. The simple parser does not respect any encoding information in the XML declaration. It skips over the internal DTD subset and ignores any information in it. Therefore, it doesn't include defaulted attribute values into the tree, even if the according attribute declaration is in the internal subset. It also doesn't expand internal or external entity references other than the predefined entities and character references</dd> 
<dt><b>-html</b></dt> 
<dd>If <i>-html</i> is specified, a fast HTML parser is used, which tries to even parse badly formed HTML into a DOM tree. If the HTML document given to parse does not have a single root element (as it was legal up to HTML 4.01) and the -forest option is not used then a html node will be inserted as document element, with the HTML input data top level elements as children.</dd> 
<dt><b>-html5</b></dt> 
<dd>This option is only available if tDOM was build with --enable-html5. Use the <i>featureinfo</i> method if you need to know if this feature is build in. If <i>-html5</i> is specified, the gumbo lib html5 parser (https://github.com/google/gumbo-parser) is used to build the DOM tree. This is, as far as it goes, XML namespace-aware (which means for example that all HTML elements are in the html5 namespace). Since this probably isn't wanted by a lot of users and adds only burden for no good in a lot of use cases <i>-html5</i> can be combined with <i>-ignorexmlns</i>, in which case all nodes and attributes in the DOM tree are not in an XML namespace. All tag and attribute names in the DOM tree will be lower case, even for foreign elements not in the xhtml, svg or mathml namespace. The DOM tree may include nodes, that the parser inserted because they are implied by the context (as &lt;head&gt;, &lt;tbody&gt;, etc.). Input longer than 4 GByte byte length is not supported by the underlying gumbo parser.</dd> 
<dt><b>-json</b></dt> 
<dd>If <i>-json</i> is specified, the <i>data</i> is expected to be a valid JSON string (according to RFC 7159). The command returns an ordinary DOM document with nesting token inside the JSON data translated into tree hierarchy. If a JSON array value is itself an object or array then container element nodes named (in a default build) arraycontainer or objectcontainer, respectively, are inserted into the tree. The JSON serialization of this document (with the domDoc method <i>asJSON</i>) is the same JSON information as the <i>data</i>, preserving JSON datatypes, allowing non-unique member names of objects while preserving their order and the full range of JSON string values. JSON datatype handling is done with an additional property &quot;sticking&quot; at the doc and tree nodes. This property isn't contained in an XML serialization of the document. If you need to store the JSON data represented by a document, store the JSON serialization and parse it back from there. Apart from this JSON type information the returned doc command or handle is an ordinary DOM doc, which may be investigated or modified with the full range of the doc and node methods. Please note that the element node names and the text node values within the tree may be outside of what the appropriate XML productions allow.</dd> 
<dt><b>-jsonroot &lt;document element name&gt;</b></dt> 
<dd>If given makes the given element name the document element of the resulting doc. The parsed content of the JSON string will be the children of this document element node.</dd> 
<dt><b>-jsonmaxnesting </b><i>integer</i><b></b></dt> 
<dd>This option only has effect if used together with the <i>-json</i> option. The current implementation uses a recursive descent JSON parser. In order to avoid using excess stack space, any JSON input that has more than a certain levels of nesting is considered invalid. The default maximum nesting is 2000. The option -jsonmaxnesting allows the user to adjust that.</dd> 
<dt><b>--</b></dt> 
<dd>The option <i>--</i> marks the end of options. To give this option isn't strictly necessary even in the case of JSON parsing, for which valid data may start with a &quot;-&quot;. If parsing json and if the second to last or last argument start with a &quot;-&quot; and isn't a known option name it will be treated as JSON data.</dd> 
<dt><b>-keepEmpties</b></dt> 
<dd>If <i>-keepEmpties</i> is specified then text nodes which contain only whitespaces will be part of the resulting DOM tree. In default case (<i>-keepEmpties</i> not given) those empty text nodes are removed at parsing time.</dd> 
<dt><b>-keepCDATA</b></dt> 
<dd>If <i>-keepCDATA</i> is specified then CDATA sections aren't added to the tree as text nodes (and, if necessary, combined with sibling text nodes into one text node) as without this option but are added as CDATA_SECTION_NODEs to the tree. Please note that the resulting tree isn't prepared for XPath selects or to be the source or the stylesheet of an XSLT transformation. If not combined with <i>-keepEmpties</i> only not whitespace only CDATA sections will be added to the resulting DOM tree.</dd> 
<dt><b>-channel </b><i>&lt;channel-ID&gt;</i><b></b></dt> 
<dd>If <i>-channel &lt;channel-ID&gt;</i> is specified, the input to be parsed is read from the specified channel. The encoding setting of the channel (via fconfigure -encoding) is respected, ie the data read from the channel are converted to UTF-8 according to the encoding settings before the data is parsed.</dd> 
<dt><b>-baseurl </b><i>&lt;baseURI&gt;</i><b></b></dt> 
<dd>If <i>-baseurl &lt;baseURI&gt;</i> is specified, the baseURI is used as the base URI of the document. External entities references in the document are resolved relative to this base URI. This base URI is also stored within the DOM tree.</dd> 
<dt><b>-feedbackAfter </b><i>&lt;#bytes&gt;</i><b></b></dt> 
<dd>If <i>-feedbackAfter &lt;#bytes&gt;</i> is specified, the Tcl command given by <i>-feedbackcmd</i> is evaluated at the first element start within the document (or an external entity) after the start of the document or external entity or the last such call after #bytes. For backward compatibility if no -feedbackcmd is given but there is a Tcl proc named ::dom::domParseFeedback this proc is used as -feedbackcmd. If there isn't such a proc and -feedbackAfter is used it is an error to not also use -feedbackcmd. If the called script raises error, then parsing will be aborted, the <i>dom parse</i> call returns error, with the script error msg as error msg. If the called script <i>return -code break</i>, the parsing will abort and the <i>dom parse</i> call will return the empty string.</dd> 
<dt><b>-feedbackcmd </b><i>&lt;script&gt;</i><b></b></dt> 
<dd>If <i>-feedbackcmd &lt;script&gt;</i> is specified, the script <i>script</i> is evaluated at the first element start within the document (or an external entity) after the start of the document or external entity or the last such call after #bytes value given by the <i>-feedbackAfter</i> option. If <i>-feedbackAfter</i> isn't given, using this option doesn't has any effect. If the called script raises error, then parsing will be aborted, the <i>dom parse</i> call returns error, with the script error msg as error msg. If the called script <i>return</i> <i>-code break</i>, the parsing will abort and the <i>dom</i> <i>parse</i> call will return the empty string.</dd> 
<dt><b>-externalentitycommand </b><i>&lt;script&gt;</i><b></b></dt> 
<dd>If <i>-externalentitycommand &lt;script&gt;</i> is specified, the specified Tcl script is called to resolve any external entities of the document. The actual evaluated command consists of this option followed by three arguments: the base uri, the system identifier of the entity and the public identifier of the entity. The base uri and the public identifier may be the empty list. The script has to return a Tcl list consisting of three elements. The first element of this list signals how the external entity is returned to the processor. Currently the two allowed types are &quot;string&quot; and &quot;channel&quot;. The second element of the list has to be the (absolute) base URI of the external entity to be parsed. The third element of the list are data, either the already read data out of the external entity as string in the case of type &quot;string&quot;, or the name of a Tcl channel, in the case of type &quot;channel&quot;. Note that if the script returns a Tcl channel, it will not be closed by the processor. It must be closed separately if it is no longer needed.</dd> 
<dt><b>-useForeignDTD </b><i>&lt;boolean&gt;</i><b></b></dt> 
<dd>If &lt;boolean&gt; is true and the document does not have an external subset, the parser will call the -externalentitycommand script with empty values for the systemId and publicID arguments. Please note that if the document also doesn't have an internal subset, the -startdoctypedeclcommand and -enddoctypedeclcommand scripts, if set, are not called.</dd> 
<dt><b>-paramentityparsing </b><i>&lt;always|never|notstandalone&gt;</i><b></b></dt> 
<dd>The <i>-paramentityparsing</i> option controls, if the parser tries to resolve the external entities (including the external DTD subset) of the document while building the DOM tree. <i>-paramentityparsing</i> requires an argument, which must be either &quot;always&quot;, &quot;never&quot;, or &quot;notstandalone&quot;. The value &quot;always&quot; means that the parser tries to resolves (recursively) all external entities of the XML source. This is the default in case <i>-paramentityparsing</i> is omitted. The value &quot;never&quot; means that only the given XML source is parsed and no external entity (including the external subset) will be resolved and parsed. The value &quot;notstandalone&quot; means, that all external entities will be resolved and parsed, with the exception of documents, which explicitly states standalone=&quot;yes&quot; in their XML declaration.</dd> 
<dt><b>-forest</b></dt> 
<dd>If this option is given, there is no need for a single root; any sequence of well-formed, balanced subtrees will be parsed into a DOM tree. This works for the expat DOM builder, the simple xml parser enabled with <i>-simple</i> and the simple HTML parser enabled -with <i>-html</i>. If used together with <i>-json</i> or <i>-html5</i> this option is ignored.</dd> 
<dt><b>-ignorexmlns</b></dt> 
<dd>It is recommended, that you only use this option with the <i>-html5</i> option. If this option is given, no node within the created DOM tree will be internally marked as placed into an XML Namespace, even if there is a default namespace in scope for un-prefixed elements or even if the element has a defined namespace prefix. One consequence is that XPath node expressions on such a DOM tree doesn't work as may be expected. Prefixed element nodes can't be selected naively and element nodes without prefix will be seen by XPath expressions as if they are not in any namespace (no matter if they are in fact should be in a default namespace). If you need to inject prefixed node names into an XPath expression use the '%' syntax described in the documentation of the of the</dd>
</dl>
<dl> 
<dt><b>domNode</b></dt> 
<dd> command method <b>selectNodes</b>.</dd>
</dl>
<dl> 
<dt><b>-billionLaughsAttackProtectionMaximumAmplification </b><i>&lt;float&gt;</i><b></b></dt> 
<dd><a href="https://en.wikipedia.org/wiki/Billion_laughs_attack">&lt;URL: https://en.wikipedia.org/wiki/Billion_laughs_attack&gt;</a> This option together with <i>-billionLaughsAttackProtectionActivationThreshold</i> gives control over the parser limits that protects against billion laugh attacks (). This option expects a float &gt;= 1.0 as argument. You should never need to use this option, because the default value (100.0) should work for any real data. If you ever need to increase this value for non-attack payload, please report.</dd> 
<dt><b>-billionLaughsAttackProtectionActivationThreshold </b><i>&lt;long&gt;</i><b></b></dt> 
<dd><a href="https://en.wikipedia.org/wiki/Billion_laughs_attack">&lt;URL: https://en.wikipedia.org/wiki/Billion_laughs_attack&gt;</a> This option together with <i>-billionLaughsAttackProtectionMaximumAmplification</i> gives control over the parser limits that protects against billion laugh attacks (). This option expects a positiv integer as argument. You should never need to use this option, because the default value (8388608) should work for any real data. If you ever need to increase this value for non-attack payload, please report.</dd>
</dl> <dl> 
<dt><b></b><b>dom</b><b> </b><b>createDocument</b><b> </b><i>docElemName</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates a new DOM document object with one element node with node name <i>docElemName</i>. The <i>objVar</i> controls the memory handling as explained above.</dd> 
<dt><b></b><b>dom</b><b> </b><b>createDocumentNS</b><b> </b><i>uri</i><b> </b><i>docElemName</i><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates a new DOM document object with one element node with node name <i>docElemName</i>. <i>Uri</i> gives the namespace of the document element to create. The <i>objVar</i> controls the memory handling as explained above.</dd> 
<dt><b></b><b>dom</b><b> </b><b>createDocumentNode</b><b> ?</b><i>-jsonType jsonType</i><b>? ?</b><i>objVar</i><b>?</b></dt> 
<dd>Creates a new 'empty' DOM document object without any element node. <i>objVar</i> controls the memory handling as explained above. If the option -jsonType is given the created document node will be of the given JSON type.</dd> 
<dt><b></b><b>dom</b><b> </b><b>createFromTypedList</b><b> </b><i>typedList</i><b> ?</b><i>objVar</i><b>?</b></dt> 

</dl> <p>Creates a new DOM document from the argument <i>typedList</i>. The <i>objVar</i> argument controls the memory handling as explained above.</p>
<p>The <i>typedList</i> argument must be a Tcl list and must follow the format of the output of the document command method <i>asTypedList</i>, see there.</p> <dl> 
<dt><b></b><b>dom</b><b> </b><b>createNodeCmd</b><b> </b><i>?-returnNodeCmd?</i><b> </b><i>?-tagName name?</i><b> </b><i>?-jsonType jsonType?</i><b> </b><i>?-namespace URI?</i><b> </b><i>?-noNamespacedAttributes?</i><b> </b><i>?-notempty?</i><b> </b><i>(element|comment|text|cdata|pi)Node</i><b> </b><i>commandName</i><b></b></dt> 
<dd>This method creates Tcl commands, which in turn create tDOM nodes. Tcl commands created by this command are only available inside a script given to the domNode methods <i>appendFromScript</i> or <i>insertBeforeFromScript</i>. If a command created with <i>createNodeCmd</i> is invoked in any other context, it will return error. The created command <i>commandName</i> replaces any existing command or procedure with that name. If the <i>commandName</i> includes any Tcl namespace qualifiers, it is created in the specified namespace. The <i>-tagName</i> option is only allowed for the elementNode type. The <i>-jsonType</i> option is only allowed for elementNode and textNode types.</dd>
</dl> <p>If such command is invoked inside a script given as argument to the domNode method <i>appendFromScript</i> or <i>insertBeforeFromScript</i> it creates a new node and appends this node at the end of the child list of the invoking element node. If the option <i>-returnNodeCmd</i> was given, the command returns the created node as Tcl command. If this option was omitted, the command returns nothing. Each command creates always the same type of node. Which type of node is created by the command is determined by the first argument to the <i>createNodeCmd</i>. The syntax of the created command depends on the type of the node it creates.</p>
<p>If the command type to create is <i>elementNode</i>, the created command will create an element node, if called. Though, if the <i>-notempty</i> flag was used in creating the node command the element node will only be created if it is not empty. Without the <i>-tagName</i> option the tag name of the created node is <i>commandName</i> without Tcl namespace qualifiers. If the <i>-tagName</i> option was given then the created elements will have the value of this option as tag name. If the <i>-jsonType</i> option was given then the created node elements will have the given JSON type. If the <i>-namespace</i> option is given the created element node will be XML namespaced and in the namespace given by the option. The element name will be literal as given either by the command name or the <i>-tagname</i> option, if that was given. An appropriate XML namespace declaration will be automatically added, to bind the prefix (if the element name has one) or the default namespace (if the element name hasn't a prefix) to the namespace if such a binding isn't in scope.</p>
<p>The syntax of the created command is:</p>

 <pre><b>elementNodeCmd</b> <i>?attributeName attributeValue ...? ?script?</i>
<b>elementNodeCmd</b> <i>?-attributeName attributeValue ...? ?script?</i>
<b>elementNodeCmd</b> <i>?name_value_list? ?script?</i>
</pre> <p>The command syntax allows three different ways to specify the attributes of the resulting element. These could be specified with <i>attributeName attributeValue</i> argument pairs, in an &quot;option style&quot; way with <i>-attriubteName attributeValue</i> argument pairs (the '-' character is only syntactical sugar and will be stripped off) or as a Tcl list with elements interpreted as attribute name and the corresponding attribute value. The attribute name elements in the list may have a leading '-' character, which will be stripped off. If the <i>elementNodeCmd</i> is called with only one argument this will be interpreted as content script.</p>
<p>If an <i>attributeName</i> is prefixed then by default the prefix will be first looked up in the <i>selectNodesNamespaces</i> prefix URI list and, if not found, looked up in the XML namespace scope of the node. If the prefix does not resolve error is raisen. If the prefix resolve then the attribute is created in this namespace (adding XML namespace declarations, if necessary). If <i>elementNodeCmd</i> was created with the flag <i>-noNamespacedAttributes</i> then no prefix lookup is done and the attribute is created with the name as given and in no XML namespace. It is recommended to not create XML namespace declarations with this.</p>
<p>Every <i>elementNodeCmd</i> accepts an optional Tcl script as last argument. This script is evaluated as recursive <i>appendFromScript</i> script with the node created by the <i>elementNodeCmd</i> as parent of all nodes created by the script.</p>
<p>If the first argument of the method is <i>textNode</i>, the command will create a text node. If the <i>-jsonType</i> option was given then the created text node will have that JSON type. The syntax of the created command is:</p>

 <pre><b>textNodeCmd</b> ?-disableOutputEscaping? <i>?data?</i>
</pre> <p>If the json type of the created text node is NULL, TRUE or FALSE then the <i>data</i> argument is optional, otherwise it this argument must be given.</p>
<p>If the json type of the created text node is the virtual type BOOLEAN then if the text value is a boolean as recognized by Tcl_GetBooleanFromObj() the json value will according and if the text node value is not a boolean value understood by Tcl the value will be writen as json string.</p>
<p>If the optional flag <i>-disableOutputEscaping</i> is given, the escaping of the ampersand character (&amp;) and the left angle bracket (&lt;) inside the data is disabled. You should use this flag carefully.</p>
<p>If the first argument of the method is <i>commentNode</i> or <i>cdataNode</i> the command will create an comment node or CDATA section node. The syntax of the created command is:</p>

 <pre><b>nodeCmd</b> <i>data</i>
</pre> <p>If the first argument of the method is <i>piNode</i>, the command will create a processing instruction node. The syntax of the created command is:</p>

 <pre><b>piNodeCmd</b> <i>target data</i>
</pre> <p>Beside the with <b>dom</b> <b>createNodeCmd</b> calls created node commands there are two more commands which automatically insert nodes into the tree inside an <b>appendFromScript</b> script.</p>

 <pre><b>tdom::fsnewNode</b> <i>?-jsonType &lt;jsonType&gt;?</i> <i>?-namespace &lt;namespace&gt;?</i> <i>?-noNamespacedAttributes?</i> <i>-notempty</i> <i>tagName</i> <i>?attributes?</i> <i>?script?</i>
</pre> <p>If called inside a fromScript context this command creates a new node <i>tagName</i> in the XML namespace <i>namespace</i> if the <i>-namespace</i> option was given and with the JSON type <i>jsonType</i> if the <i>-jsonType</i> option was given and appends this node at the end of the child list of the invoking element node. The other flags will also work as if given at the creation of an element creating command; see there. The <i>attributes</i> and <i>script</i> arguments will also be processed as if given to an element creating node command. If called outside a fromScript context this command will raise error.</p>

 <pre><b>tdom::fsinsertNode</b> <i>node</i>
</pre> <p>If called inside a fromScript context this command instead of creating a new node appends the as argument given node at the end of the child list of the invoking element node. The node is unlinked from its previous place. If called outside a fromScript context this command will raise error.</p> <dl> 
<dt><b></b><b>dom</b><b> </b><b>fromScriptContext</b><b> ?</b><i>objVar</i><b>?</b></dt> 
<dd>If called inside a fromScript context this method returns the node on which the script context appends nodes to the child list. Otherwise it returns error.</dd>
</dl> <p>If you create nodeCmds with the -notempty the returned node may have vanished outside the evaluation context if it is still empty at the end of the evaluation.</p> <dl> 
<dt><b></b><b>dom</b><b> </b><b>setStoreLineColumn</b><b> </b><i>?boolean</i><b>?</b></dt> 
<dd>If switched on, the DOM nodes will contain line and column position information for the original XML document after parsing. The default is not to store line and column position information.</dd> 
<dt><b></b><b>dom</b><b> </b><b>setNameCheck</b><b> </b><i>?boolean</i><b>?</b></dt> 
<dd>If NameCheck is true, every method which expects an XML Name, a full qualified name or a processing instructing target will check, if the given string is valid according to its production rule. For commands created with the <i>createNodeCmd</i> method to be used in the context of <i>appendFromScript</i> the status of the flag at creation time decides. If NameCheck is true at creation time, the command will check its arguments, otherwise not. The <i>setNameCheck</i> set this flag. It returns the current NameCheck flag state. The default state for NameCheck is true.</dd> 
<dt><b></b><b>dom</b><b> </b><b>setTextCheck</b><b> </b><i>?boolean</i><b>?</b></dt> 
<dd>If TextCheck is true, every command which expects XML Chars, a comment, a CDATA section value or a processing instructing value will check, if the given string is valid according to its production rule. For commands created with the <i>createNodeCmd</i> method to be used in the context of <i>appendFromScript</i> the status of the flag at creation time decides. If TextCheck is true at creation time, the command will check its arguments, otherwise not.The <i>setTextCheck</i> method sets this flag. It returns the current TextCheck flag state. The default state for TextCheck is true.</dd> 
<dt><b></b><b>dom</b><b> </b><b>setObjectCommands</b><b> ?</b><i>(automatic|token|command)</i><b>?</b></dt> 
<dd>Controls if documents and nodes are created as Tcl commands or as token to be used with the domNode and domDoc commands. If the mode is 'automatic', then methods used at Tcl commands will create Tcl commands and methods used at doc or node tokes will create tokens. If the mode is 'command' then always Tcl commands will be created. If the mode is 'token', then always token will be created. The method returns the current mode. This method is an experimental interface.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isName</b><b> </b><i>name</i><b></b></dt> 
<dd>Returns 1 if <i>name</i> is a valid XML Name according to production 5 of the XML 1.0 recommendation. This means that <i>name</i> is a valid XML element or attribute name. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isPIName</b><b> </b><i>name</i><b></b></dt> 
<dd>Returns 1 if <i>name</i> is a valid XML processing instruction target according to production 17 of the XML 1.0 recommendation. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isNCName</b><b> </b><i>name</i><b></b></dt> 
<dd>Returns 1 if <i>name</i> is a valid NCName according to production 4 of the of the Namespaces in XML recommendation. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isQName</b><b> </b><i>name</i><b></b></dt> 
<dd>Returns 1 if <i>name</i> is a valid QName according to production 6 of the of the Namespaces in XML recommendation. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isCharData</b><b> </b><i>string</i><b></b></dt> 
<dd>Returns 1 if every character in <i>string</i> is a valid XML Char according to production 2 of the XML 1.0 recommendation. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isHTML5CustomName</b><b> </b><i>string</i><b></b></dt> 
<dd>Returns 1 if <i>string</i> is a HTML5 valid custom element name (according to https://html.spec.whatwg.org/#valid-custom-element-name at 26 June 2024, it's a living standard). Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>clearString</b><b> ?</b><i>-replace</i><b>? </b><i>string</i><b></b></dt> 
<dd>Returns the string given as argument cleared out from any characters not allowed as XML parsed character data. If the <i>-replace</i> option is given then instead of removing such characters are replaced with \uFFFD.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isBMPCharData</b><b> </b><i>string</i><b></b></dt> 
<dd>Returns 1 if every character in <i>string</i> is a valid XML Char with a Unicode code point within the Basic Multilingual Plane (that means, that every character within the string is at most 3 bytes long). Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isComment</b><b> </b><i>string</i><b></b></dt> 
<dd>Returns 1 if <i>string</i> is a valid comment according to production 15 of the XML 1.0 recommendation. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isCDATA</b><b> </b><i>string</i><b></b></dt> 
<dd>Returns 1 if <i>string</i> is valid according to production 20 of the XML 1.0 recommendation. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>isPIValue</b><b> </b><i>string</i><b></b></dt> 
<dd>Returns 1 if <i>string</i> is valid according to production 16 of the XML 1.0 recommendation. Otherwise it returns 0.</dd> 
<dt><b></b><b>dom</b><b> </b><b>jsonEscape</b><b> </b><i>string</i><b></b></dt> 
<dd>Returns the given <i>string</i> argument escaped in a way that if the returned string is used literary in a JSON document it is read by any confirming JSON parser as the original string.</dd> 
<dt><b></b><b>dom</b><b> </b><b>featureinfo</b><b> </b><i>feature</i><b></b></dt> 
<dd>This method provides information about the used build options and the expat version. The valid values for the <i>feature</i> argument are:</dd>
</dl> <dl> 
<dt><b>expatversion</b></dt> 
<dd>Returns the version of the underlyling expat version as string, something like &quot;exapt_2.1.0&quot;. This is what the expat API function XML_ExpatVersion() returns.</dd> 
<dt><b>expatmajorversion</b></dt> 
<dd>Returns the major version of the at build time used expat version as integer.</dd> 
<dt><b>expatminorversion</b></dt> 
<dd>Returns the minor version of the at build time used expat version as integer.</dd> 
<dt><b>expatmicroversion</b></dt> 
<dd>Returns the micro version of the at build time used expat version as integer.</dd> 
<dt><b>dtd</b></dt> 
<dd>Returns as boolean if build with <i>--enable-dtd</i>.</dd> 
<dt><b>ns</b></dt> 
<dd>Returns as boolean if build with <i>--enable-ns</i>.</dd> 
<dt><b>unknown</b></dt> 
<dd>Returns as boolean if build with <i>--enable-unknown</i>.</dd> 
<dt><b>tdomalloc</b></dt> 
<dd>Returns as boolean if build with <i>--enable-tdomalloc</i>.</dd> 
<dt><b>lessns</b></dt> 
<dd>Returns as boolean if build with <i>--enable-lessns</i>.</dd> 
<dt><b>TCL_UTF_MAX</b></dt> 
<dd>Returns the TCL_UTF_MAX value of the Tcl core, tDOM was build with as integer</dd> 
<dt><b>html5</b></dt> 
<dd>Returns as boolean, if build with <i>--enable-html5</i>.</dd> 
<dt><b>versionhash</b></dt> 
<dd>Returns the fossil repository version hash.</dd> 
<dt><b>pullparser</b></dt> 
<dd>Returns as boolean if the pullparser command is build in.</dd> 
<dt><b>schema</b></dt> 
<dd>Returns as boolean if the tDOM schema features are build in.</dd> 
<dt><b>largedata</b></dt> 
<dd>Returns as boolean if the expat library configuration allows pcdata content of an XML element. Could be true only if build with Tcl 9 for a 64-bit architecture and then depends if the build-in expat version is used with default configuration or if the used system expat library is capable enough for this (typically not). are build in.</dd>
</dl> <h2>KEYWORDS</h2>
<p>XML, DOM, document, node, parsing</p>
