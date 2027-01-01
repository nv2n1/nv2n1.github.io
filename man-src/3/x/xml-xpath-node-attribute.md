---
title: "XML::XPath::Node::Attribute(3)"
name: "xml-xpath-node-attribute"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpath-node-attribute/"
description: "Attribute – a single attribute"
---

<p>Attribute – a single attribute</p> <h2>API</h2> <h3>new ( key, value, prefix )</h3>
<p>Create a new attribute node.</p> <h3>getName</h3>
<p>Returns the key for the attribute</p> <h3>getLocalName</h3>
<p>As getName above, but without namespace information</p> <h3>getNodeValue / getData</h3>
<p>Returns the value</p> <h3>setNodeValue</h3>
<p>Sets the value of the attribute node.</p> <h3>getPrefix</h3>
<p>Returns the prefix</p> <h3>getNamespace</h3>
<p>Return the namespace.</p> <h3>toString</h3>
<p>Generates key=&quot;value&quot;, encoded correctly.</p>
