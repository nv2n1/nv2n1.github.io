---
title: "XML::LibXML::Reader(3)"
name: "xml-libxml-reader"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-reader/"
description: "XML::LibXML::Reader – XML::LibXML::Reader - interface to libxml2 pull parser"
---

<p>XML::LibXML::Reader – XML::LibXML::Reader - interface to libxml2 pull parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML::Reader;
  my $reader = XML::LibXML::Reader-&gt;new(location =&gt; "file.xml")
         or die "cannot read file.xml\n";
  while ($reader-&gt;read) {
    processNode($reader);
  }
  sub processNode {
      my $reader = shift;
      printf "%d %d %s %d\n", ($reader-&gt;depth,
                               $reader-&gt;nodeType,
                               $reader-&gt;name,
                               $reader-&gt;isEmptyElement);
  }</code></pre><p>or</p><pre><code>  my $reader = XML::LibXML::Reader-&gt;new(location =&gt; "file.xml")
         or die "cannot read file.xml\n";
    $reader-&gt;preservePattern('//table/tr');
    $reader-&gt;finish;
    print $reader-&gt;document-&gt;toString(1);</code></pre><h2>DESCRIPTION</h2>
<p>This is a perl interface to libxml2's pull-parser implementation xmlTextReader <i>http://xmlsoft.org/html/libxml-xmlreader.html</i>. This feature requires at least libxml2-2.6.21. Pull-parsers (such as StAX in Java, or XmlReader in C#) use an iterator approach to parse XML documents. They are easier to program than event-based parser (SAX) and much more lightweight than tree-based parser (DOM), which load the complete tree into memory.</p>
<p>The Reader acts as a cursor going forward on the document stream and stopping at each node on the way. At every point, the DOM-like methods of the Reader object allow one to examine the current node (name, namespace, attributes, etc.)</p>
<p>The user's code keeps control of the progress and simply calls the read() function repeatedly to progress to the next node in the document order. Other functions provide means for skipping complete sub-trees, or nodes until a specific element, etc.</p>
<p>At every time, only a very limited portion of the document is kept in the memory, which makes the API more memory-efficient than using DOM. However, it is also possible to mix Reader with DOM. At every point the user may copy the current node (optionally expanded into a complete sub-tree) from the processed document to another DOM tree, or to instruct the Reader to collect sub-document in form of a DOM tree consisting of selected nodes.</p>
<p>Reader API also supports namespaces, xml:base, entity handling, and DTD validation. Schema and RelaxNG validation support will probably be added in some later revision of the Perl interface.</p>
<p>The naming of methods compared to libxml2 and C# XmlTextReader has been changed slightly to match the conventions of XML::LibXML. Some functions have been changed or added with respect to the C interface.</p> <h2>CONSTRUCTOR</h2>
<p>Depending on the XML source, the Reader object can be created with either of:</p>

<pre>  my $reader = XML::LibXML::Reader-&gt;new( location =&gt; &quot;file.xml&quot;, ... );
    my $reader = XML::LibXML::Reader-&gt;new( string =&gt; $xml_string, ... );
    my $reader = XML::LibXML::Reader-&gt;new( IO =&gt; $file_handle, ... );
    my $reader = XML::LibXML::Reader-&gt;new( FD =&gt; fileno(STDIN), ... );
    my $reader = XML::LibXML::Reader-&gt;new( DOM =&gt; $dom, ... );
</pre>
<p>where ... are (optional) reader options described below in &quot;Reader options&quot; or various parser options described in XML::LibXML::Parser. The constructor recognizes the following XML sources:</p> <h3>Source specification</h3>
<dl> 
<dt>location</dt> 
<dd>Read XML from a local file or (non-HTTPS) URL.</dd> 
<dt>string</dt> 
<dd>Read XML from a string.</dd> 
<dt>IO</dt> 
<dd>Read XML a Perl IO filehandle.</dd> 
<dt>FD</dt> 
<dd>Read XML from a file descriptor (bypasses Perl I/O layer, only applicable to filehandles for regular files or pipes). Possibly faster than IO.</dd> 
<dt>DOM</dt> 
<dd>Use reader API to walk through a pre-parsed XML::LibXML::Document.</dd>
</dl> <h3>Reader options</h3>
<dl> 
<dt>encoding =&gt; $encoding</dt> 
<dd>override document encoding.</dd> 
<dt>RelaxNG =&gt; $rng_schema</dt> 
<dd>can be used to pass either a XML::LibXML::RelaxNG object or a filename or (non-HTTPS) URL of a RelaxNG schema to the constructor. The schema is then used to validate the document as it is processed.</dd> 
<dt>Schema =&gt; $xsd_schema</dt> 
<dd>can be used to pass either a XML::LibXML::Schema object or a filename or (non-HTTPS) URL of a W3C XSD schema to the constructor. The schema is then used to validate the document as it is processed.</dd> 
<dt>...</dt> 
<dd>the reader further supports various parser options described in XML::LibXML::Parser (specifically those labeled by /reader/).</dd>
</dl> <h2>METHODS CONTROLLING PARSING PROGRESS</h2>
<dl> 
<dt>read ()</dt> 
<dd>Moves the position to the next node in the stream, exposing its properties. <p>Returns 1 if the node was read successfully, 0 if there is no more nodes to read, or -1 in case of error</p> </dd> 
<dt>readAttributeValue ()</dt> 
<dd>Parses an attribute value into one or more Text and EntityReference nodes. <p>Returns 1 in case of success, 0 if the reader was not positioned on an attribute node or all the attribute values have been read, or -1 in case of error.</p> </dd> 
<dt>readState ()</dt> 
<dd>Gets the read state of the reader. Returns the state value, or -1 in case of error. The module exports constants for the Reader states, see STATES below.</dd> 
<dt>depth ()</dt> 
<dd>The depth of the node in the tree, starts at 0 for the root node.</dd> 
<dt>next ()</dt> 
<dd>Skip to the node following the current one in the document order while avoiding the sub-tree if any. Returns 1 if the node was read successfully, 0 if there is no more nodes to read, or -1 in case of error.</dd> 
<dt>nextElement (localname?,nsURI?)</dt> 
<dd>Skip nodes following the current one in the document order until a specific element is reached. The element's name must be equal to a given localname if defined, and its namespace must equal to a given nsURI if defined. Either of the arguments can be undefined (or omitted, in case of the latter or both). <p>Returns 1 if the element was found, 0 if there is no more nodes to read, or -1 in case of error.</p> </dd> 
<dt>nextPatternMatch (compiled_pattern)</dt> 
<dd>Skip nodes following the current one in the document order until an element matching a given compiled pattern is reached. See XML::LibXML::Pattern for information on compiled patterns. See also the &quot;matchesPattern&quot; method. <p>Returns 1 if the element was found, 0 if there is no more nodes to read, or -1 in case of error.</p> </dd> 
<dt>skipSiblings ()</dt> 
<dd>Skip all nodes on the same or lower level until the first node on a higher level is reached. In particular, if the current node occurs in an element, the reader stops at the end tag of the parent element, otherwise it stops at a node immediately following the parent node. <p>Returns 1 if successful, 0 if end of the document is reached, or -1 in case of error.</p> </dd> 
<dt>nextSibling ()</dt> 
<dd>It skips to the node following the current one in the document order while avoiding the sub-tree if any. <p>Returns 1 if the node was read successfully, 0 if there is no more nodes to read, or -1 in case of error</p> </dd> 
<dt>nextSiblingElement (name?,nsURI?)</dt> 
<dd>Like nextElement but only processes sibling elements of the current node (moving forward using &quot;nextSibling ()&quot; rather than &quot;read ()&quot;, internally). <p>Returns 1 if the element was found, 0 if there is no more sibling nodes, or -1 in case of error.</p> </dd> 
<dt>finish ()</dt> 
<dd>Skip all remaining nodes in the document, reaching end of the document. <p>Returns 1 if successful, 0 in case of error.</p> </dd> 
<dt>close ()</dt> 
<dd>This method releases any resources allocated by the current instance and closes any underlying input. It returns 0 on failure and 1 on success. This method is automatically called by the destructor when the reader is forgotten, therefore you do not have to call it directly.</dd>
</dl> <h2>METHODS EXTRACTING INFORMATION</h2>
<dl> 
<dt>name ()</dt> 
<dd>Returns the qualified name of the current node, equal to (Prefix:)LocalName.</dd> 
<dt>nodeType ()</dt> 
<dd>Returns the type of the current node. See NODE TYPES below.</dd> 
<dt>localName ()</dt> 
<dd>Returns the local name of the node.</dd> 
<dt>prefix ()</dt> 
<dd>Returns the prefix of the namespace associated with the node.</dd> 
<dt>namespaceURI ()</dt> 
<dd>Returns the URI defining the namespace associated with the node.</dd> 
<dt>isEmptyElement ()</dt> 
<dd>Check if the current node is empty, this is a bit bizarre in the sense that &lt;a/&gt; will be considered empty while &lt;a&gt;&lt;/a&gt; will not.</dd> 
<dt>hasValue ()</dt> 
<dd>Returns true if the node can have a text value.</dd> 
<dt>value ()</dt> 
<dd>Provides the text value of the node if present or undef if not available.</dd> 
<dt>readInnerXml ()</dt> 
<dd>Reads the contents of the current node, including child nodes and markup. Returns a string containing the XML of the node's content, or undef if the current node is neither an element nor attribute, or has no child nodes.</dd> 
<dt>readOuterXml ()</dt> 
<dd>Reads the contents of the current node, including child nodes and markup. <p>Returns a string containing the XML of the node including its content, or undef if the current node is neither an element nor attribute.</p> </dd> 
<dt><b>nodePath()</b></dt> 
<dd>Returns a canonical location path to the current element from the root node to the current node. Namespaced elements are matched by '*', because there is no way to declare prefixes within XPath patterns. Unlike XML::LibXML::Node::nodePath(), this function does not provide sibling counts (i.e. instead of e.g. '/a/b[1]' and '/a/b[2]' you get '/a/b' for both matches).</dd> 
<dt>matchesPattern(compiled_pattern)</dt> 
<dd>Returns a true value if the current node matches a compiled pattern. See XML::LibXML::Pattern for information on compiled patterns. See also the &quot;nextPatternMatch&quot; method.</dd>
</dl> <h2>METHODS EXTRACTING DOM NODES</h2>
<dl> 
<dt>document ()</dt> 
<dd>Provides access to the document tree built by the reader. This function can be used to collect the preserved nodes (see preserveNode() and preservePattern). <p>CAUTION: Never use this function to modify the tree unless reading of the whole document is completed!</p> </dd> 
<dt>copyCurrentNode (deep)</dt> 
<dd>This function is similar a DOM function copyNode(). It returns a copy of the currently processed node as a corresponding DOM object. Use deep = 1 to obtain the full sub-tree.</dd> 
<dt>preserveNode ()</dt> 
<dd>This tells the XML Reader to preserve the current node in the document tree. A document tree consisting of the preserved nodes and their content can be obtained using the method document() once parsing is finished. <p>Returns the node or NULL in case of error.</p> </dd> 
<dt>preservePattern (pattern,\%ns_map)</dt> 
<dd>This tells the XML Reader to preserve all nodes matched by the pattern (which is a streaming XPath subset). A document tree consisting of the preserved nodes and their content can be obtained using the method document() once parsing is finished. <p>An optional second argument can be used to provide a HASH reference mapping prefixes used by the XPath to namespace URIs.</p> <p>The XPath subset available with this function is described at</p>  <pre>  http://www.w3.org/TR/xmlschema-1/#Selector
    </pre> <p>and matches the production</p>  <pre>  Path ::= ('.//')? ( Step '/' )* ( Step | '@' NameTest )
    </pre> <p>Returns a positive number in case of success and -1 in case of error</p> </dd>
</dl> <h2>METHODS PROCESSING ATTRIBUTES</h2>
<dl> 
<dt>attributeCount ()</dt> 
<dd>Provides the number of attributes of the current node.</dd> 
<dt>hasAttributes ()</dt> 
<dd>Whether the node has attributes.</dd> 
<dt>getAttribute (name)</dt> 
<dd>Provides the value of the attribute with the specified qualified name. <p>Returns a string containing the value of the specified attribute, or undef in case of error.</p> </dd> 
<dt>getAttributeNs (localName, namespaceURI)</dt> 
<dd>Provides the value of the specified attribute. <p>Returns a string containing the value of the specified attribute, or undef in case of error.</p> </dd> 
<dt>getAttributeNo (no)</dt> 
<dd>Provides the value of the attribute with the specified index relative to the containing element. <p>Returns a string containing the value of the specified attribute, or undef in case of error.</p> </dd> 
<dt>isDefault ()</dt> 
<dd>Returns true if the current attribute node was generated from the default value defined in the DTD.</dd> 
<dt>moveToAttribute (name)</dt> 
<dd>Moves the position to the attribute with the specified local name and namespace URI. <p>Returns 1 in case of success, -1 in case of error, 0 if not found</p> </dd> 
<dt>moveToAttributeNo (no)</dt> 
<dd>Moves the position to the attribute with the specified index relative to the containing element. <p>Returns 1 in case of success, -1 in case of error, 0 if not found</p> </dd> 
<dt>moveToAttributeNs (localName,namespaceURI)</dt> 
<dd>Moves the position to the attribute with the specified local name and namespace URI. <p>Returns 1 in case of success, -1 in case of error, 0 if not found</p> </dd> 
<dt>moveToFirstAttribute ()</dt> 
<dd>Moves the position to the first attribute associated with the current node. <p>Returns 1 in case of success, -1 in case of error, 0 if not found</p> </dd> 
<dt>moveToNextAttribute ()</dt> 
<dd>Moves the position to the next attribute associated with the current node. <p>Returns 1 in case of success, -1 in case of error, 0 if not found</p> </dd> 
<dt>moveToElement ()</dt> 
<dd>Moves the position to the node that contains the current attribute node. <p>Returns 1 in case of success, -1 in case of error, 0 if not moved</p> </dd> 
<dt>isNamespaceDecl ()</dt> 
<dd>Determine whether the current node is a namespace declaration rather than a regular attribute. <p>Returns 1 if the current node is a namespace declaration, 0 if it is a regular attribute or other type of node, or -1 in case of error.</p> </dd>
</dl> <h2>OTHER METHODS</h2>
<dl> 
<dt>lookupNamespace (prefix)</dt> 
<dd>Resolves a namespace prefix in the scope of the current element. <p>Returns a string containing the namespace URI to which the prefix maps or undef in case of error.</p> </dd> 
<dt>encoding ()</dt> 
<dd>Returns a string containing the encoding of the document or undef in case of error.</dd> 
<dt>standalone ()</dt> 
<dd>Determine the standalone status of the document being read. Returns 1 if the document was declared to be standalone, 0 if it was declared to be not standalone, or -1 if the document did not specify its standalone status or in case of error.</dd> 
<dt>xmlVersion ()</dt> 
<dd>Determine the XML version of the document being read. Returns a string containing the XML version of the document or undef in case of error.</dd> 
<dt>baseURI ()</dt> 
<dd>Returns the base URI of a given node.</dd> 
<dt>isValid ()</dt> 
<dd>Retrieve the validity status from the parser. <p>Returns 1 if valid, 0 if no, and -1 in case of error.</p> </dd> 
<dt>xmlLang ()</dt> 
<dd>The xml:lang scope within which the node resides.</dd> 
<dt>lineNumber ()</dt> 
<dd>Provide the line number of the current parsing point.</dd> 
<dt>columnNumber ()</dt> 
<dd>Provide the column number of the current parsing point.</dd> 
<dt>byteConsumed ()</dt> 
<dd>This function provides the current index of the parser relative to the start of the current entity. This function is computed in bytes from the beginning starting at zero and finishing at the size in bytes of the file if parsing a file. The function is of constant cost if the input is UTF-8 but can be costly if run on non-UTF-8 input.</dd> 
<dt>setParserProp (prop =&gt; value, ...)</dt> 
<dd>Change the parser processing behaviour by changing some of its internal properties. The following properties are available with this function: ``load_ext_dtd'', ``complete_attributes'', ``validation'', ``expand_entities''. <p>Since some of the properties can only be changed before any read has been done, it is best to set the parsing properties at the constructor.</p> <p>Returns 0 if the call was successful, or -1 in case of error</p> </dd> 
<dt>getParserProp (prop)</dt> 
<dd>Get value of an parser internal property. The following property names can be used: ``load_ext_dtd'', ``complete_attributes'', ``validation'', ``expand_entities''. <p>Returns the value, usually 0 or 1, or -1 in case of error.</p> </dd>
</dl> <h2>DESTRUCTION</h2>
<p>XML::LibXML takes care of the reader object destruction when the last reference to the reader object goes out of scope. The document tree is preserved, though, if either of $reader-&gt;document or $reader-&gt;preserveNode was used and references to the document tree exist.</p> <h2>NODE TYPES</h2>
<p>The reader interface provides the following constants for node types (the constant symbols are exported by default or if tag &quot;:types&quot; is used).</p>

<pre>  XML_READER_TYPE_NONE                    =&gt; 0
  XML_READER_TYPE_ELEMENT                 =&gt; 1
  XML_READER_TYPE_ATTRIBUTE               =&gt; 2
  XML_READER_TYPE_TEXT                    =&gt; 3
  XML_READER_TYPE_CDATA                   =&gt; 4
  XML_READER_TYPE_ENTITY_REFERENCE        =&gt; 5
  XML_READER_TYPE_ENTITY                  =&gt; 6
  XML_READER_TYPE_PROCESSING_INSTRUCTION  =&gt; 7
  XML_READER_TYPE_COMMENT                 =&gt; 8
  XML_READER_TYPE_DOCUMENT                =&gt; 9
  XML_READER_TYPE_DOCUMENT_TYPE           =&gt; 10
  XML_READER_TYPE_DOCUMENT_FRAGMENT       =&gt; 11
  XML_READER_TYPE_NOTATION                =&gt; 12
  XML_READER_TYPE_WHITESPACE              =&gt; 13
  XML_READER_TYPE_SIGNIFICANT_WHITESPACE  =&gt; 14
  XML_READER_TYPE_END_ELEMENT             =&gt; 15
  XML_READER_TYPE_END_ENTITY              =&gt; 16
  XML_READER_TYPE_XML_DECLARATION         =&gt; 17
</pre> <h2>STATES</h2>
<p>The following constants represent the values returned by readState(). They are exported by default, or if tag &quot;:states&quot; is used:</p>

<pre>  XML_READER_NONE      =&gt; -1
  XML_READER_START     =&gt;  0
  XML_READER_ELEMENT   =&gt;  1
  XML_READER_END       =&gt;  2
  XML_READER_EMPTY     =&gt;  3
  XML_READER_BACKTRACK =&gt;  4
  XML_READER_DONE      =&gt;  5
  XML_READER_ERROR     =&gt;  6
</pre> <h2>SEE ALSO</h2>
<p>XML::LibXML::Pattern for information about compiled patterns.</p>
<p>http://xmlsoft.org/html/libxml-xmlreader.html</p>
<p>http://dotgnu.org/pnetlib-doc/System/Xml/XmlTextReader.html</p> <h2>ORIGINAL IMPLEMENTATION</h2>
<p>Heiko Klein, &lt;H.Klein@gmx.net&lt;gt&gt; and Petr Pajas</p> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
