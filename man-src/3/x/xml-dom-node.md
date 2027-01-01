---
title: "XML::DOM::Node(3)"
name: "xml-dom-node"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-node/"
description: "XML::DOM::Node – Super class of all nodes in XML::DOM"
---

<p>XML::DOM::Node – Super class of all nodes in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::Node is the super class of all nodes in an XML::DOM document. This means that all nodes that subclass XML::DOM::Node also inherit all the methods that XML::DOM::Node implements.</p> <h3>GLOBAL VARIABLES</h3>
<dl> 
<dt>@NodeNames</dt> 
<dd>The variable @XML::DOM::Node::NodeNames maps the node type constants to strings. It is used by XML::DOM::Node::getNodeTypeName.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>getNodeType</dt> 
<dd>Return an integer indicating the node type. See XML::DOM constants.</dd> 
<dt>getNodeName</dt> 
<dd>Return a property or a hardcoded string, depending on the node type. Here are the corresponding functions or values:  <pre> Attr                   getName
 AttDef                 getName
 AttlistDecl            getName
 CDATASection           &quot;#cdata-section&quot;
 Comment                &quot;#comment&quot;
 Document               &quot;#document&quot;
 DocumentType           getNodeName
 DocumentFragment       &quot;#document-fragment&quot;
 Element                getTagName
 ElementDecl            getName
 EntityReference        getEntityName
 Entity                 getNotationName
 Notation               getName
 ProcessingInstruction  getTarget
 Text                   &quot;#text&quot;
 XMLDecl                &quot;#xml-declaration&quot;
    </pre> <p><b>Not In DOM Spec</b>: AttDef, AttlistDecl, ElementDecl and XMLDecl were added for completeness.</p> </dd> 
<dt>getNodeValue and setNodeValue (value)</dt> 
<dd>Returns a string or undef, depending on the node type. This method is provided for completeness. In other languages it saves the programmer an upcast. The value is either available thru some other method defined in the subclass, or else undef is returned. Here are the corresponding methods: Attr::getValue, Text::getData, CDATASection::getData, Comment::getData, ProcessingInstruction::getData.</dd> 
<dt>getParentNode and setParentNode (parentNode)</dt> 
<dd>The parent of this node. All nodes, except Document, DocumentFragment, and Attr may have a parent. However, if a node has just been created and not yet added to the tree, or if it has been removed from the tree, this is undef.</dd> 
<dt>getChildNodes</dt> 
<dd>A NodeList that contains all children of this node. If there are no children, this is a NodeList containing no nodes. The content of the returned NodeList is &quot;live&quot; in the sense that, for instance, changes to the children of the node object that it was created from are immediately reflected in the nodes returned by the NodeList accessors; it is not a static snapshot of the content of the node. This is true for every NodeList, including the ones returned by the getElementsByTagName method. <p>NOTE: this implementation does not return a &quot;live&quot; NodeList for getElementsByTagName. See CAVEATS.</p> <p>When this method is called in a list context, it returns a regular perl list containing the child nodes. Note that this list is not &quot;live&quot;. E.g.</p>  <pre> @list = $node-&gt;getChildNodes;        # returns a perl list
 $nodelist = $node-&gt;getChildNodes;    # returns a NodeList (object reference)
 for my $kid ($node-&gt;getChildNodes)   # iterate over the children of $node
    </pre> </dd> 
<dt>getFirstChild</dt> 
<dd>The first child of this node. If there is no such node, this returns undef.</dd> 
<dt>getLastChild</dt> 
<dd>The last child of this node. If there is no such node, this returns undef.</dd> 
<dt>getPreviousSibling</dt> 
<dd>The node immediately preceding this node. If there is no such node, this returns undef.</dd> 
<dt>getNextSibling</dt> 
<dd>The node immediately following this node. If there is no such node, this returns undef.</dd> 
<dt>getAttributes</dt> 
<dd>A NamedNodeMap containing the attributes (Attr nodes) of this node (if it is an Element) or undef otherwise. Note that adding/removing attributes from the returned object, also adds/removes attributes from the Element node that the NamedNodeMap came from.</dd> 
<dt>getOwnerDocument</dt> 
<dd>The Document object associated with this node. This is also the Document object used to create new nodes. When this node is a Document this is undef.</dd> 
<dt>insertBefore (newChild, refChild)</dt> 
<dd>Inserts the node newChild before the existing child node refChild. If refChild is undef, insert newChild at the end of the list of children. <p>If newChild is a DocumentFragment object, all of its children are inserted, in the same order, before refChild. If the newChild is already in the tree, it is first removed.</p> <p>Return Value: The node being inserted.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>HIERARCHY_REQUEST_ERR <p>Raised if this node is of a type that does not allow children of the type of the newChild node, or if the node to insert is one of this node's ancestors.</p> </li> <li>WRONG_DOCUMENT_ERR <p>Raised if newChild was created from a different document than the one that created this node.</p> </li> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li> <li>NOT_FOUND_ERR <p>Raised if refChild is not a child of this node.</p> </li>
</ul> 
<dl> 
<dt>replaceChild (newChild, oldChild)</dt> 
<dd>Replaces the child node oldChild with newChild in the list of children, and returns the oldChild node. If the newChild is already in the tree, it is first removed. <p>Return Value: The node replaced.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>HIERARCHY_REQUEST_ERR <p>Raised if this node is of a type that does not allow children of the type of the newChild node, or it the node to put in is one of this node's ancestors.</p> </li> <li>WRONG_DOCUMENT_ERR <p>Raised if newChild was created from a different document than the one that created this node.</p> </li> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li> <li>NOT_FOUND_ERR <p>Raised if oldChild is not a child of this node.</p> </li>
</ul> 
<dl> 
<dt>removeChild (oldChild)</dt> 
<dd>Removes the child node indicated by oldChild from the list of children, and returns it. <p>Return Value: The node removed.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li> <li>NOT_FOUND_ERR <p>Raised if oldChild is not a child of this node.</p> </li>
</ul> 
<dl> 
<dt>appendChild (newChild)</dt> 
<dd>Adds the node newChild to the end of the list of children of this node. If the newChild is already in the tree, it is first removed. If it is a DocumentFragment object, the entire contents of the document fragment are moved into the child list of this node <p>Return Value: The node added.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>HIERARCHY_REQUEST_ERR <p>Raised if this node is of a type that does not allow children of the type of the newChild node, or if the node to append is one of this node's ancestors.</p> </li> <li>WRONG_DOCUMENT_ERR <p>Raised if newChild was created from a different document than the one that created this node.</p> </li> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li>
</ul> 
<dl> 
<dt>hasChildNodes</dt> 
<dd>This is a convenience method to allow easy determination of whether a node has any children. <p>Return Value: 1 if the node has any children, 0 otherwise.</p> </dd> 
<dt>cloneNode (deep)</dt> 
<dd>Returns a duplicate of this node, i.e., serves as a generic copy constructor for nodes. The duplicate node has no parent (parentNode returns undef.). <p>Cloning an Element copies all attributes and their values, including those generated by the XML processor to represent defaulted attributes, but this method does not copy any text it contains unless it is a deep clone, since the text is contained in a child Text node. Cloning any other type of node simply returns a copy of this node.</p> <p>Parameters: <br/> <i>deep</i> If true, recursively clone the subtree under the specified node. If false, clone only the node itself (and its attributes, if it is an Element).</p> <p>Return Value: The duplicate node.</p> </dd> 
<dt>normalize</dt> 
<dd>Puts all Text nodes in the full depth of the sub-tree underneath this Element into a &quot;normal&quot; form where only markup (e.g., tags, comments, processing instructions, CDATA sections, and entity references) separates Text nodes, i.e., there are no adjacent Text nodes. This can be used to ensure that the DOM view of a document is the same as if it were saved and re-loaded, and is useful when operations (such as XPointer lookups) that depend on a particular document tree structure are to be used. <p><b>Not In DOM Spec</b>: In the DOM Spec this method is defined in the Element and Document class interfaces only, but it doesn't hurt to have it here...</p> </dd> 
<dt>getElementsByTagName (name [, recurse])</dt> 
<dd>Returns a NodeList of all descendant elements with a given tag name, in the order in which they would be encountered in a preorder traversal of the Element tree. <p>Parameters: <br/> <i>name</i> The name of the tag to match on. The special value &quot;*&quot; matches all tags. <br/> <i>recurse</i> Whether it should return only direct child nodes (0) or any descendant that matches the tag name (1). This argument is optional and defaults to 1. It is not part of the DOM spec.</p> <p>Return Value: A list of matching Element nodes.</p> <p>NOTE: this implementation does not return a &quot;live&quot; NodeList for getElementsByTagName. See CAVEATS.</p> <p>When this method is called in a list context, it returns a regular perl list containing the result nodes. E.g.</p>  <pre> @list = $node-&gt;getElementsByTagName(&quot;tag&quot;);       # returns a perl list
 $nodelist = $node-&gt;getElementsByTagName(&quot;tag&quot;);   # returns a NodeList (object ref.)
 for my $elem ($node-&gt;getElementsByTagName(&quot;tag&quot;)) # iterate over the result nodes
    </pre> </dd>
</dl> <h3>Additional methods not in the DOM Spec</h3>
<dl> 
<dt>getNodeTypeName</dt> 
<dd>Return the string describing the node type. E.g. returns &quot;ELEMENT_NODE&quot; if getNodeType returns ELEMENT_NODE. It uses @XML::DOM::Node::NodeNames.</dd> 
<dt>toString</dt> 
<dd>Returns the entire subtree as a string.</dd> 
<dt>printToFile (filename)</dt> 
<dd>Prints the entire subtree to the file with the specified filename. <p>Croaks: if the file could not be opened for writing.</p> </dd> 
<dt>printToFileHandle (handle)</dt> 
<dd>Prints the entire subtree to the file handle. E.g. to print to STDOUT:  <pre> $node-&gt;printToFileHandle (\*STDOUT);
    </pre> </dd> 
<dt>print (obj)</dt> 
<dd>Prints the entire subtree using the object's print method. E.g to print to a FileHandle object:  <pre> $f = new FileHandle (&quot;file.out&quot;, &quot;w&quot;);
 $node-&gt;print ($f);
    </pre> </dd> 
<dt>getChildIndex (child)</dt> 
<dd>Returns the index of the child node in the list returned by getChildNodes. <p>Return Value: the index or -1 if the node is not found.</p> </dd> 
<dt>getChildAtIndex (index)</dt> 
<dd>Returns the child node at the specified index or undef.</dd> 
<dt>addText (text)</dt> 
<dd>Appends the specified string to the last child if it is a Text node, or else appends a new Text node (with the specified text.) <p>Return Value: the last child if it was a Text node or else the new Text node.</p> </dd> 
<dt>dispose</dt> 
<dd>Removes all circular references in this node and its descendants so the objects can be claimed for garbage collection. The objects should not be used afterwards.</dd> 
<dt>setOwnerDocument (doc)</dt> 
<dd>Sets the ownerDocument property of this node and all its children (and attributes etc.) to the specified document. This allows the user to cut and paste document subtrees between different XML::DOM::Documents. The node should be removed from the original document first, before calling setOwnerDocument. <p>This method does nothing when called on a Document node.</p> </dd> 
<dt>isAncestor (parent)</dt> 
<dd>Returns 1 if parent is an ancestor of this node or if it is this node itself.</dd> 
<dt>expandEntityRefs (str)</dt> 
<dd>Expands all the entity references in the string and returns the result. The entity references can be character references (e.g. &quot;&amp;#123;&quot; or &quot;&amp;#x1fc2&quot;), default entity references (&quot;&amp;quot;&quot;, &quot;&amp;gt;&quot;, &quot;&amp;lt;&quot;, &quot;&amp;apos;&quot; and &quot;&amp;amp;&quot;) or entity references defined in Entity objects as part of the DocumentType of the owning Document. Character references are expanded into UTF-8. Parameter entity references (e.g. %ent;) are not expanded.</dd> 
<dt>to_sax ( %HANDLERS )</dt> 
<dd>E.g.  <pre> $node-&gt;to_sax (DocumentHandler =&gt; $my_handler, 
                Handler =&gt; $handler2 );
    </pre> <p>%HANDLERS may contain the following handlers:</p> </dd>
</dl> <ul> <li>DocumentHandler</li> <li>DTDHandler</li> <li>EntityResolver</li> <li>Handler <p>Default handler when one of the above is not specified</p> </li>
</ul> <p>Each XML::DOM::Node generates the appropriate SAX callbacks (for the appropriate SAX handler.) Different SAX handlers can be plugged in to accomplish different things, e.g. XML::Checker would check the node (currently only Document and Element nodes are supported), XML::Handler::BuildDOM would create a new DOM subtree (thereby, in essence, copying the Node) and in the near future, XML::Writer could print the node. All Perl SAX related work is still in flux, so this interface may change a little.</p>
<p>See PerlSAX for the description of the SAX interface.</p> <dl> 
<dt>check ( [$checker] )</dt> 
<dd>See descriptions for <b>check()</b> in XML::DOM::Document and XML::DOM::Element.</dd> 
<dt>xql ( @XQL_OPTIONS )</dt> 
<dd>To use the xql method, you must first <i>use</i> XML::XQL and XML::XQL::DOM. This method is basically a shortcut for:  <pre> $query = new XML::XQL::Query ( @XQL_OPTIONS );
 return $query-&gt;solve ($node);
    </pre> <p>If the first parameter in @XQL_OPTIONS is the XQL expression, you can leave off the 'Expr' keyword, so:</p>  <pre> $node-&gt;xql (&quot;doc//elem1[@attr]&quot;, @other_options);
    </pre> <p>is identical to:</p>  <pre> $node-&gt;xql (Expr =&gt; &quot;doc//elem1[@attr]&quot;, @other_options);
    </pre> <p>See XML::XQL::Query for other available XQL_OPTIONS. See XML::XQL and XML::XQL::Tutorial for more info.</p> </dd> 
<dt>isHidden ()</dt> 
<dd>Whether the node is hidden. See Hidden Nodes for details.</dd>
</dl>
