---
title: "XML::DOM::Element(3)"
name: "xml-dom-element"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-element/"
description: "XML::DOM::Element – An XML element node in XML::DOM"
---

<p>XML::DOM::Element – An XML element node in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::Element extends XML::DOM::Node.</p>
<p>By far the vast majority of objects (apart from text) that authors encounter when traversing a document are Element nodes. Assume the following XML document:</p>

<pre>     &lt;elementExample id=&quot;demo&quot;&gt;
       &lt;subelement1/&gt;
       &lt;subelement2&gt;&lt;subsubelement/&gt;&lt;/subelement2&gt;
     &lt;/elementExample&gt;
</pre>
<p>When represented using DOM, the top node is an Element node for &quot;elementExample&quot;, which contains two child Element nodes, one for &quot;subelement1&quot; and one for &quot;subelement2&quot;. &quot;subelement1&quot; contains no child nodes.</p>
<p>Elements may have attributes associated with them; since the Element interface inherits from Node, the generic Node interface method getAttributes may be used to retrieve the set of all attributes for an element. There are methods on the Element interface to retrieve either an Attr object by name or an attribute value by name. In XML, where an attribute value may contain entity references, an Attr object should be retrieved to examine the possibly fairly complex sub-tree representing the attribute value. On the other hand, in HTML, where all attributes have simple string values, methods to directly access an attribute value can safely be used as a convenience.</p> <h3>METHODS</h3>
<dl> 
<dt>getTagName</dt> 
<dd>The name of the element. For example, in:  <pre>               &lt;elementExample id=&quot;demo&quot;&gt;
                       ...
               &lt;/elementExample&gt;
    </pre> <p>tagName has the value &quot;elementExample&quot;. Note that this is case-preserving in XML, as are all of the operations of the DOM.</p> </dd> 
<dt>getAttribute (name)</dt> 
<dd>Retrieves an attribute value by name. <p>Return Value: The Attr value as a string, or the empty string if that attribute does not have a specified or default value.</p> </dd> 
<dt>setAttribute (name, value)</dt> 
<dd>Adds a new attribute. If an attribute with that name is already present in the element, its value is changed to be that of the value parameter. This value is a simple string, it is not parsed as it is being set. So any markup (such as syntax to be recognized as an entity reference) is treated as literal text, and needs to be appropriately escaped by the implementation when it is written out. In order to assign an attribute value that contains entity references, the user must create an Attr node plus any Text and EntityReference nodes, build the appropriate subtree, and use setAttributeNode to assign it as the value of an attribute. <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>INVALID_CHARACTER_ERR <p>Raised if the specified name contains an invalid character.</p> </li> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li>
</ul> 
<dl> 
<dt>removeAttribute (name)</dt> 
<dd>Removes an attribute by name. If the removed attribute has a default value it is immediately replaced. <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </dd>
</dl> 
<dl> 
<dt>getAttributeNode</dt> 
<dd>Retrieves an Attr node by name. <p>Return Value: The Attr node with the specified attribute name or undef if there is no such attribute.</p> </dd> 
<dt>setAttributeNode (attr)</dt> 
<dd>Adds a new attribute. If an attribute with that name is already present in the element, it is replaced by the new one. <p>Return Value: If the newAttr attribute replaces an existing attribute with the same name, the previously existing Attr node is returned, otherwise undef is returned.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>WRONG_DOCUMENT_ERR <p>Raised if newAttr was created from a different document than the one that created the element.</p> </li> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li> <li>INUSE_ATTRIBUTE_ERR <p>Raised if newAttr is already an attribute of another Element object. The DOM user must explicitly clone Attr nodes to re-use them in other elements.</p> </li>
</ul> 
<dl> 
<dt>removeAttributeNode (oldAttr)</dt> 
<dd>Removes the specified attribute. If the removed Attr has a default value it is immediately replaced. If the Attr already is the default value, nothing happens and nothing is returned. <p>Parameters: <br/> <i>oldAttr</i> The Attr node to remove from the attribute list.</p> <p>Return Value: The Attr node that was removed.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li> <li>NOT_FOUND_ERR <p>Raised if oldAttr is not an attribute of the element.</p> </li>
</ul>  <h3>Additional methods not in the DOM Spec</h3>
<dl> 
<dt>setTagName (newTagName)</dt> 
<dd>Sets the tag name of the Element. Note that this method is not portable between DOM implementations. <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the specified name contains an invalid character.</p> </dd>
</dl> 
<dl> 
<dt>check ($checker)</dt> 
<dd>Uses the specified XML::Checker to validate the document. NOTE: an XML::Checker must be supplied. The checker can be created in different ways, e.g. when parsing a document with XML::DOM::ValParser, or with <b>XML::DOM::Document::createChecker()</b>. See XML::Checker for more info.</dd>
</dl>
