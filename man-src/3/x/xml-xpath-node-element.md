---
title: "XML::XPath::Node::Element(3)"
name: "xml-xpath-node-element"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpath-node-element/"
description: "Element – an <element>"
---

<p>Element – an &lt;element&gt;</p> <h2>API</h2> <h3>new ( name, prefix )</h3>
<p>Create a new Element node with name &quot;name&quot; and prefix &quot;prefix&quot;. The name be &quot;prefix:local&quot; if prefix is defined. I know that sounds weird, but it works ;-)</p> <h3>getName</h3>
<p>Returns the name (including &quot;prefix:&quot; if defined) of this element.</p> <h3>getLocalName</h3>
<p>Returns just the local part of the name (the bit after &quot;prefix:&quot;).</p> <h3>getChildNodes</h3>
<p>Returns the children of this element. In list context returns a list. In scalar context returns an array ref.</p> <h3>getChildNode ( pos )</h3>
<p>Returns the child at position pos.</p> <h3>appendChild ( childnode )</h3>
<p>Appends the child node to the list of current child nodes.</p> <h3>removeChild ( childnode )</h3>
<p>Removes the supplied child node from the list of current child nodes.</p> <h3>getAttribute ( name )</h3>
<p>Returns the attribute node with key name.</p> <h3>getAttributes / getAttributeNodes</h3>
<p>Returns the attribute nodes. In list context returns a list. In scalar context returns an array ref.</p> <h3>appendAttribute ( attrib_node)</h3>
<p>Appends the attribute node to the list of attributes (XML::XPath stores attributes in order).</p> <h3>getNamespace ( prefix )</h3>
<p>Returns the namespace node by the given prefix</p> <h3>getNamespaces / getNamespaceNodes</h3>
<p>Returns the namespace nodes. In list context returns a list. In scalar context returns an array ref.</p> <h3>appendNamespace ( ns_node )</h3>
<p>Appends the namespace node to the list of namespaces.</p> <h3>getPrefix</h3>
<p>Returns the prefix of this element</p> <h3>getExpandedName</h3>
<p>Returns the expanded name of this element (not yet implemented right).</p> <h3>string_value</h3>
<p>For elements, the string_value is the concatenation of all string_values of all text-descendants of the element node in document order.</p> <h3>toString ( [ norecurse ] )</h3>
<p>Output (and all children) the node to a string. Doesn't process children if the norecurse option is a true value.</p>
