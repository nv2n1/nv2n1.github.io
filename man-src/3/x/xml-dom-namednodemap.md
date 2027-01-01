---
title: "XML::DOM::NamedNodeMap(3)"
name: "xml-dom-namednodemap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-namednodemap/"
description: "XML::DOM::NamedNodeMap – A hash table interface for XML::DOM"
---

<p>XML::DOM::NamedNodeMap – A hash table interface for XML::DOM</p> <h2>DESCRIPTION</h2>
<p>Objects implementing the NamedNodeMap interface are used to represent collections of nodes that can be accessed by name. Note that NamedNodeMap does not inherit from NodeList; NamedNodeMaps are not maintained in any particular order. Objects contained in an object implementing NamedNodeMap may also be accessed by an ordinal index, but this is simply to allow convenient enumeration of the contents of a NamedNodeMap, and does not imply that the DOM specifies an order to these Nodes.</p>
<p>Note that in this implementation, the objects added to a NamedNodeMap are kept in order.</p> <h3>METHODS</h3>
<dl> 
<dt>getNamedItem (name)</dt> 
<dd>Retrieves a node specified by name. <p>Return Value: A Node (of any type) with the specified name, or undef if the specified name did not identify any node in the map.</p> </dd> 
<dt>setNamedItem (arg)</dt> 
<dd>Adds a node using its nodeName attribute. <p>As the nodeName attribute is used to derive the name which the node must be stored under, multiple nodes of certain types (those that have a &quot;special&quot; string value) cannot be stored as the names would clash. This is seen as preferable to allowing nodes to be aliased.</p> <p>Parameters: <br/> <i>arg</i> A node to store in a named node map.</p> <p>The node will later be accessible using the value of the nodeName attribute of the node. If a node with that name is already present in the map, it is replaced by the new one.</p> <p>Return Value: If the new Node replaces an existing node with the same name the previously existing Node is returned, otherwise undef is returned.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>WRONG_DOCUMENT_ERR <p>Raised if arg was created from a different document than the one that created the NamedNodeMap.</p> </li> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this NamedNodeMap is readonly.</p> </li> <li>INUSE_ATTRIBUTE_ERR <p>Raised if arg is an Attr that is already an attribute of another Element object. The DOM user must explicitly clone Attr nodes to re-use them in other elements.</p> </li>
</ul> 
<dl> 
<dt>removeNamedItem (name)</dt> 
<dd>Removes a node specified by name. If the removed node is an Attr with a default value it is immediately replaced. <p>Return Value: The node removed from the map or undef if no node with such a name exists.</p> <p>DOMException:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>NOT_FOUND_ERR <p>Raised if there is no node named name in the map.</p> </dd>
</dl> 
<dl> 
<dt>item (index)</dt> 
<dd>Returns the indexth item in the map. If index is greater than or equal to the number of nodes in the map, this returns undef. <p>Return Value: The node at the indexth position in the NamedNodeMap, or undef if that is not a valid index.</p> </dd> 
<dt>getLength</dt> 
<dd>Returns the number of nodes in the map. The range of valid child node indices is 0 to length-1 inclusive.</dd>
</dl> <h3>Additional methods not in the DOM Spec</h3>
<dl> 
<dt>getValues</dt> 
<dd>Returns a NodeList with the nodes contained in the NamedNodeMap. The NodeList is &quot;live&quot;, in that it reflects changes made to the NamedNodeMap. <p>When this method is called in a list context, it returns a regular perl list containing the values. Note that this list is not &quot;live&quot;. E.g.</p>  <pre> @list = $map-&gt;getValues;        # returns a perl list
 $nodelist = $map-&gt;getValues;    # returns a NodeList (object ref.)
 for my $val ($map-&gt;getValues)   # iterate over the values
    </pre> </dd> 
<dt>getChildIndex (node)</dt> 
<dd>Returns the index of the node in the NodeList as returned by getValues, or -1 if the node is not in the NamedNodeMap.</dd> 
<dt>dispose</dt> 
<dd>Removes all circular references in this NamedNodeMap and its descendants so the objects can be claimed for garbage collection. The objects should not be used afterwards.</dd>
</dl>
