---
title: "XML::DOM::NodeList(3)"
name: "xml-dom-nodelist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-nodelist/"
description: "XML::DOM::NodeList – A node list as used by XML::DOM"
---

<p>XML::DOM::NodeList – A node list as used by XML::DOM</p> <h2>DESCRIPTION</h2>
<p>The NodeList interface provides the abstraction of an ordered collection of nodes, without defining or constraining how this collection is implemented.</p>
<p>The items in the NodeList are accessible via an integral index, starting from 0.</p>
<p>Although the DOM spec states that all NodeLists are &quot;live&quot; in that they always reflect changes to the DOM tree, the NodeList returned by getElementsByTagName is not live in this implementation. See CAVEATS for details.</p> <h3>METHODS</h3>
<dl> 
<dt>item (index)</dt> 
<dd>Returns the indexth item in the collection. If index is greater than or equal to the number of nodes in the list, this returns undef.</dd> 
<dt>getLength</dt> 
<dd>The number of nodes in the list. The range of valid child node indices is 0 to length-1 inclusive.</dd>
</dl> <h3>Additional methods not in the DOM Spec</h3>
<dl> 
<dt>dispose</dt> 
<dd>Removes all circular references in this NodeList and its descendants so the objects can be claimed for garbage collection. The objects should not be used afterwards.</dd>
</dl>
