---
title: "XML::XPath::Node(3)"
name: "xml-xpath-node"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpath-node/"
description: "XML::XPath::Node – internal representation of a node"
---

<p>XML::XPath::Node – internal representation of a node</p> <h2>API</h2>
<p>The Node API aims to emulate DOM to some extent, however the API isn't quite compatible with DOM. This is to ease transition from XML::DOM programming to XML::XPath. Compatibility with DOM may arise once XML::DOM gets namespace support.</p> <h3>new</h3>
<p>Creates a new node. See the sub-classes for parameters to pass to <b>new()</b>.</p> <h3>getNodeType</h3>
<p>Returns one of ELEMENT_NODE, TEXT_NODE, COMMENT_NODE, ATTRIBUTE_NODE, PROCESSING_INSTRUCTION_NODE or NAMESPACE_NODE. UNKNOWN_NODE is returned if the sub-class doesn't implement getNodeType - but that means something is broken! The constants are exported by default from XML::XPath::Node. The constants have the same numeric value as the XML::DOM versions.</p> <h3>getParentNode</h3>
<p>Returns the parent of this node, or undef if this is the root node. Note that the root node is the root node in terms of XPath - not the root element node.</p> <h3>to_sax ( $handler | %handlers )</h3>
<p>Generates sax calls to the handler or handlers. See the PerlSAX docs for details (not yet implemented correctly).</p> <h2>MORE INFO</h2>
<p>See the sub-classes for the meaning of the rest of the API:</p>
<ul> <li>XML::XPath::Node::Element</li> <li>XML::XPath::Node::Attribute</li> <li>XML::XPath::Node::Namespace</li> <li>XML::XPath::Node::Text</li> <li>XML::XPath::Node::Comment</li> <li>XML::XPath::Node::PI</li>
</ul>
