---
title: "LaTeXML::Core::Document(3)"
name: "latexml-core-document"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-document/"
description: "\"LaTeXML::Core::Document\" – represents an XML document under construction."
---

<p>&quot;LaTeXML::Core::Document&quot; – represents an XML document under construction.</p> <h2>DESCRIPTION</h2>
<p>A &quot;LaTeXML::Core::Document&quot; represents an XML document being constructed by LaTeXML, and also provides the methods for constructing it. It extends LaTeXML::Common::Object.</p>
<p>LaTeXML will have digested the source material resulting in a LaTeXML::Core::List (from a LaTeXML::Core::Stomach) of LaTeXML::Core::Boxs, LaTeXML::Core::Whatsits and sublists. At this stage, a document is created and it is responsible for `absorbing' the digested material. Generally, the LaTeXML::Core::Boxs and LaTeXML::Core::Lists create text nodes, whereas the LaTeXML::Core::Whatsits create &quot;XML&quot; document fragments, elements and attributes according to the defining LaTeXML::Core::Definition::Constructor.</p>
<p>Most document construction occurs at a <i>current insertion point</i> where material will be added, and which moves along with the inserted material. The LaTeXML::Common::Model, derived from various declarations and document type, is consulted to determine whether an insertion is allowed and when elements may need to be automatically opened or closed in order to carry out a given insertion. For example, a &quot;subsection&quot; element will typically be closed automatically when it is attempted to open a &quot;section&quot; element.</p>
<p>In the methods described here, the term $qname is used for XML qualified names. These are tag names with a namespace prefix. The prefix should be one registered with the current Model, for use within the code. This prefix is not necessarily the same as the one used in any DTD, but should be mapped to the a Namespace URI that was registered for the DTD.</p>
<p>The arguments named $node are an XML::LibXML node.</p>
<p>The methods here are grouped into three sections covering basic access to the document, insertion methods at the current insertion point, and less commonly used, lower-level, document manipulation methods.</p> <h3>Accessors</h3>
<dl> 
<dt>&quot;$doc = $document-&gt;getDocument;&quot;</dt> 
<dd>Returns the &quot;XML::LibXML::Document&quot; currently being constructed.</dd> 
<dt>&quot;$doc = $document-&gt;getModel;&quot;</dt> 
<dd>Returns the &quot;LaTeXML::Common::Model&quot; that represents the document model used for this document.</dd> 
<dt>&quot;$node = $document-&gt;getNode;&quot;</dt> 
<dd>Returns the node at the <i>current insertion point</i> during construction. This node is considered still to be `open'; any insertions will go into it (if possible). The node will be an &quot;XML::LibXML::Element&quot;, &quot;XML::LibXML::Text&quot; or, initially, &quot;XML::LibXML::Document&quot;.</dd> 
<dt>&quot;$node = $document-&gt;getElement;&quot;</dt> 
<dd>Returns the closest ancestor to the current insertion point that is an Element.</dd> 
<dt>&quot;$node = $document-&gt;getChildElement($node);&quot;</dt> 
<dd>Returns a list of the child elements, if any, of the $node.</dd> 
<dt>&quot;@nodes = $document-&gt;getLastChildElement($node);&quot;</dt> 
<dd>Returns the last child element of the $node, if it has one, else undef.</dd> 
<dt>&quot;$node = $document-&gt;getFirstChildElement($node);&quot;</dt> 
<dd>Returns the first child element of the $node, if it has one, else undef.</dd> 
<dt>&quot;@nodes = $document-&gt;findnodes($xpath,$node);&quot;</dt> 
<dd>Returns a list of nodes matching the given $xpath expression. The <i>context node</i> for $xpath is $node, if given, otherwise it is the document element.</dd> 
<dt>&quot;$node = $document-&gt;findnode($xpath,$node);&quot;</dt> 
<dd>Returns the first node matching the given $xpath expression. The <i>context node</i> for $xpath is $node, if given, otherwise it is the document element.</dd> 
<dt>&quot;$node = $document-&gt;getNodeQName($node);&quot;</dt> 
<dd>Returns the qualified name (localname with namespace prefix) of the given $node. The namespace prefix mapping is the code mapping of the current document model.</dd> 
<dt>&quot;$boolean = $document-&gt;canContain($tag,$child);&quot;</dt> 
<dd>Returns whether an element $tag can contain a child $child. $tag and $child can be nodes, qualified names of nodes (prefix:localname), or one of a set of special symbols &quot;#PCDATA&quot;, &quot;#Comment&quot;, &quot;#Document&quot; or &quot;#ProcessingInstruction&quot;.</dd> 
<dt>&quot;$boolean = $document-&gt;canContainIndirect($tag,$child);&quot;</dt> 
<dd>Returns whether an element $tag can contain a child $child either directly, or after automatically opening one or more autoOpen-able elements.</dd> 
<dt>&quot;$boolean = $document-&gt;canContainSomehow($tag,$child);&quot;</dt> 
<dd>Returns whether an element $tag can contain a child $child either directly, or after automatically opening one or more autoOpen-able elements.</dd> 
<dt>&quot;$boolean = $document-&gt;canHaveAttribute($tag,$attrib);&quot;</dt> 
<dd>Returns whether an element $tag can have an attribute named $attrib.</dd> 
<dt>&quot;$boolean = $document-&gt;canAutoOpen($tag);&quot;</dt> 
<dd>Returns whether an element $tag is able to be automatically opened.</dd> 
<dt>&quot;$boolean = $document-&gt;canAutoClose($node);&quot;</dt> 
<dd>Returns whether the node $node can be automatically closed.</dd>
</dl> <h3>Construction Methods</h3>
<p>These methods are the most common ones used for construction of documents. They generally operate by creating new material at the <i>current insertion point</i>. That point initially is just the document itself, but it moves along to follow any new insertions. These methods also adapt to the document model so as to automatically open or close elements, when it is required for the pending insertion and allowed by the document model (See Tag).</p>
<dl> 
<dt>&quot;$xmldoc = $document-&gt;finalize;&quot;</dt> 
<dd>This method finalizes the document by cleaning up various temporary attributes, and returns the XML::LibXML::Document that was constructed.</dd> 
<dt>&quot;@nodes = $document-&gt;absorb($digested);&quot;</dt> 
<dd>Absorb the $digested object into the document at the current insertion point according to its type. Various of the the other methods are invoked as needed, and document nodes may be automatically opened or closed according to the document model. <p>This method returns the nodes that were constructed. Note that the nodes may include children of other nodes, and nodes that may already have been removed from the document (See filterChildren and filterDeleted). Also, text insertions are often merged with existing text nodes; in such cases, the whole text node is included in the result.</p> </dd> 
<dt>&quot;$document-&gt;insertElement($qname,$content,%attributes);&quot;</dt> 
<dd>This is a shorthand for creating an element $qname (with given attributes), absorbing $content from within that new node, and then closing it. The $content must be digested material, either a single box, or an array of boxes, which will be absorbed into the element. This method returns the newly created node, although it will no longer be the current insertion point.</dd> 
<dt>&quot;$document-&gt;insertMathToken($string,%attributes);&quot;</dt> 
<dd>Insert a math token (XMTok) containing the string $string with the given attributes. Useful attributes would be name, role, font. Returns the newly inserted node.</dd> 
<dt>&quot;$document-&gt;insertComment($text);&quot;</dt> 
<dd>Insert, and return, a comment with the given $text into the current node.</dd> 
<dt>&quot;$document-&gt;insertPI($op,%attributes);&quot;</dt> 
<dd>Insert, and return, a ProcessingInstruction into the current node.</dd> 
<dt>&quot;$document-&gt;openText($text,$font);&quot;</dt> 
<dd>Open a text node in font $font, performing any required automatic opening and closing of intermedate nodes (including those needed for font changes) and inserting the string $text into it.</dd> 
<dt>&quot;$document-&gt;openElement($qname,%attributes);&quot;</dt> 
<dd>Open an element, named $qname and with the given attributes. This will be inserted into the current node while performing any required automatic opening and closing of intermedate nodes. The new element is returned, and also becomes the current insertion point. An error (fatal if in &quot;Strict&quot; mode) is signalled if there is no allowed way to insert such an element into the current node.</dd> 
<dt>&quot;$document-&gt;closeElement($qname);&quot;</dt> 
<dd>Close the closest open element named $qname including any intermedate nodes that may be automatically closed. If that is not possible, signal an error. The closed node's parent becomes the current node. This method returns the closed node.</dd> 
<dt>&quot;$node = $document-&gt;isOpenable($qname);&quot;</dt> 
<dd>Check whether it is possible to open a $qname element at the current insertion point.</dd> 
<dt>&quot;$node = $document-&gt;isCloseable($qname);&quot;</dt> 
<dd>Check whether it is possible to close a $qname element, returning the node that would be closed if possible, otherwise undef.</dd> 
<dt>&quot;$document-&gt;maybeCloseElement($qname);&quot;</dt> 
<dd>Close a $qname element, if it is possible to do so, returns the closed node if it was found, else undef.</dd> 
<dt>&quot;$document-&gt;addAttribute($key=&gt;$value);&quot;</dt> 
<dd>Add the given attribute to the node nearest to the current insertion point that is allowed to have it. This does not change the current insertion point.</dd> 
<dt>&quot;$document-&gt;closeToNode($node);&quot;</dt> 
<dd>This method closes all children of $node until $node becomes the insertion point. Note that it closes any open nodes, not only autoCloseable ones.</dd>
</dl>
<p><i>Internal Insertion Methods</i></p>
<p>These are described as an aide to understanding the code; they rarely, if ever, should be used outside this module.</p>
<dl> 
<dt>&quot;$document-&gt;setNode($node);&quot;</dt> 
<dd>Sets the <i>current insertion point</i> to be $node. This should be rarely used, if at all; The construction methods of document generally maintain the notion of insertion point automatically. This may be useful to allow insertion into a different part of the document, but you probably want to set the insertion point back to the previous node, afterwards.</dd> 
<dt>&quot;$string = $document-&gt;getInsertionContext($levels);&quot;</dt> 
<dd>For debugging, return a string showing the context of the current insertion point; that is, the string of the nodes leading up to it. if $levels is defined, show only that many nodes.</dd> 
<dt>&quot;$node = $document-&gt;find_insertion_point($qname);&quot;</dt> 
<dd>This internal method is used to find the appropriate point, relative to the current insertion point, that an element with the specified $qname can be inserted. That position may require automatic opening or closing of elements, according to what is allowed by the document model.</dd> 
<dt>&quot;@nodes = getInsertionCandidates($node);&quot;</dt> 
<dd>Returns a list of elements where an arbitrary insertion might take place. Roughly this is a list starting with $node, followed by its parent and the parents siblings (in reverse order), followed by the grandparent and siblings (in reverse order).</dd> 
<dt>&quot;$node = $document-&gt;floatToElement($qname);&quot;</dt> 
<dd>Finds the nearest element at or preceding the current insertion point (see &quot;getInsertionCandidates&quot;), that can accept an element $qname; it moves the insertion point to that point, and returns the previous insertion point. Generally, after doing whatever you need at the new insertion point, you should call &quot;$document-&gt;setNode($node);&quot; to restore the insertion point. If no such point is found, the insertion point is left unchanged, and undef is returned.</dd> 
<dt>&quot;$node = $document-&gt;floatToAttribute($key);&quot;</dt> 
<dd>This method works the same as &quot;floatToElement&quot;, but find the nearest element that can accept the attribute $key.</dd> 
<dt>&quot;$node = $document-&gt;openText_internal($text);&quot;</dt> 
<dd>This is an internal method, used by &quot;openText&quot;, that assumes the insertion point has been appropriately adjusted.)</dd> 
<dt>&quot;$node = $document-&gt;openMathText_internal($text);&quot;</dt> 
<dd>This internal method appends $text to the current insertion point, which is assumed to be a math node. It checks for math ligatures and carries out any combinations called for.</dd> 
<dt>&quot;$node = $document-&gt;closeText_internal();&quot;</dt> 
<dd>This internal method closes the current node, which should be a text node. It carries out any text ligatures on the content.</dd> 
<dt>&quot;$node = $document-&gt;closeNode_internal($node);&quot;</dt> 
<dd>This internal method closes any open text or element nodes starting at the current insertion point, up to and including $node. Afterwards, the parent of $node will be the current insertion point. It condenses the tree to avoid redundant font switching elements.</dd> 
<dt>&quot;$document-&gt;afterOpen($node);&quot;</dt> 
<dd>Carries out any afterOpen operations that have been recorded (using &quot;Tag&quot;) for the element name of $node.</dd> 
<dt>&quot;$document-&gt;afterClose($node);&quot;</dt> 
<dd>Carries out any afterClose operations that have been recorded (using &quot;Tag&quot;) for the element name of $node.</dd>
</dl> <h3>Document Modification</h3>
<p>The following methods are used to perform various sorts of modification and rearrangements of the document, after the normal flow of insertion has taken place. These may be needed after an environment (or perhaps the whole document) has been completed and one needs to analyze what it contains to decide on the appropriate representation.</p>
<dl> 
<dt>&quot;$document-&gt;setAttribute($node,$key,$value);&quot;</dt> 
<dd>Sets the attribute $key to $value on $node. This method is preferred over the direct LibXML one, since it takes care of decoding namespaces (if $key is a qname), and also manages recording of xml:id's.</dd> 
<dt>&quot;$document-&gt;recordID($id,$node);&quot;</dt> 
<dd>Records the association of the given $node with the $id, which should be the &quot;xml:id&quot; attribute of the $node. Usually this association will be maintained by the methods that create nodes or set attributes.</dd> 
<dt>&quot;$document-&gt;unRecordID($id);&quot;</dt> 
<dd>Removes the node associated with the given $id, if any. This might be needed if a node is deleted.</dd> 
<dt>&quot;$document-&gt;modifyID($id);&quot;</dt> 
<dd>Adjusts $id, if needed, so that it is unique. It does this by appending a letter and incrementing until it finds an id that is not yet associated with a node.</dd> 
<dt>&quot;$node = $document-&gt;lookupID($id);&quot;</dt> 
<dd>Returns the node, if any, that is associated with the given $id.</dd> 
<dt>&quot;$document-&gt;setNodeBox($node,$box);&quot;</dt> 
<dd>Records the $box (being a Box, Whatsit or List), that was (presumably) responsible for the creation of the element $node. This information is useful for determining source locations, original TeX strings, and so forth.</dd> 
<dt>&quot;$box = $document-&gt;getNodeBox($node);&quot;</dt> 
<dd>Returns the $box that was responsible for creating the element $node.</dd> 
<dt>&quot;$document-&gt;setNodeFont($node,$font);&quot;</dt> 
<dd>Records the font object that encodes the font that should be used to display any text within the element $node.</dd> 
<dt>&quot;$font = $document-&gt;getNodeFont($node);&quot;</dt> 
<dd>Returns the font object associated with the element $node.</dd> 
<dt>&quot;$node = $document-&gt;openElementAt($point,$qname,%attributes);&quot;</dt> 
<dd>Opens a new child element in $point with the qualified name $qname and with the given attributes. This method is not affected by, nor does it affect, the current insertion point. It does manage namespaces, xml:id's and associating a box, font and locator with the new element, as well as running any &quot;afterOpen&quot; operations.</dd> 
<dt>&quot;$node = $document-&gt;closeElementAt($node);&quot;</dt> 
<dd>Closes $node. This method is not affected by, nor does it affect, the current insertion point. However, it does run any &quot;afterClose&quot; operations, so any element that was created using the lower-level &quot;openElementAt&quot; should be closed using this method.</dd> 
<dt>&quot;$node = $document-&gt;appendClone($node,@newchildren);&quot;</dt> 
<dd>Appends clones of @newchildren to $node. This method modifies any ids found within @newchildren (using &quot;modifyID&quot;), and fixes up any references to those ids within the clones so that they refer to the modified id.</dd> 
<dt>&quot;$node = $document-&gt;wrapNodes($qname,@nodes);&quot;</dt> 
<dd>This method wraps the @nodes by a new element with qualified name $qname, that new node replaces the first of @node. The remaining nodes in @nodes must be following siblings of the first one. <p>NOTE: Does this need multiple nodes? If so, perhaps some kind of movenodes helper? Otherwise, what about attributes?</p> </dd> 
<dt>&quot;$node = $document-&gt;unwrapNodes($node);&quot;</dt> 
<dd>Unwrap the children of $node, by replacing $node by its children.</dd> 
<dt>&quot;$node = $document-&gt;replaceNode($node,@nodes);&quot;</dt> 
<dd>Replace $node by @nodes; presumably they are some sort of descendant nodes.</dd> 
<dt>&quot;$node = $document-&gt;renameNode($node,$newname);&quot;</dt> 
<dd>Rename $node to the tagname $newname; equivalently replace $node by a new node with name $newname and copy the attributes and contents. It is assumed that $newname can contain those attributes and contents.</dd> 
<dt>&quot;@nodes = $document-&gt;filterDeletions(@nodes);&quot;</dt> 
<dd>This function is useful with &quot;$doc-&quot;absorb($box)&gt;, when you want to filter out any nodes that have been deleted and no longer appear in the document.</dd> 
<dt>&quot;@nodes = $document-&gt;filterChildren(@nodes);&quot;</dt> 
<dd>This function is useful with &quot;$doc-&quot;absorb($box)&gt;, when you want to filter out any nodes that are children of other nodes in @nodes.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
