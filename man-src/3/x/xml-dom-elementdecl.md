---
title: "XML::DOM::ElementDecl(3)"
name: "xml-dom-elementdecl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-elementdecl/"
description: "XML::DOM::ElementDecl – An XML ELEMENT declaration in XML::DOM"
---

<p>XML::DOM::ElementDecl – An XML ELEMENT declaration in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::ElementDecl extends XML::DOM::Node but is not part of the DOM Level 1 specification.</p>
<p>This node represents an Element declaration, e.g.</p>

<pre> &lt;!ELEMENT address (street+, city, state, zip, country?)&gt;
</pre> <h3>METHODS</h3>
<dl> 
<dt>getName</dt> 
<dd>Returns the Element tagName.</dd> 
<dt>getModel and setModel (model)</dt> 
<dd>Returns and sets the model as a string, e.g. &quot;(street+, city, state, zip, country?)&quot; in the above example.</dd>
</dl>
