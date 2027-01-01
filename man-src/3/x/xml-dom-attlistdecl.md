---
title: "XML::DOM::AttlistDecl(3)"
name: "xml-dom-attlistdecl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-attlistdecl/"
description: "XML::DOM::AttlistDecl – An XML ATTLIST declaration in XML::DOM"
---

<p>XML::DOM::AttlistDecl – An XML ATTLIST declaration in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::AttlistDecl extends XML::DOM::Node but is not part of the DOM Level 1 specification.</p>
<p>This node represents an ATTLIST declaration, e.g.</p>

<pre> &lt;!ATTLIST person
   sex      (male|female)  #REQUIRED
   hair     CDATA          &quot;bold&quot;
   eyes     (none|one|two) &quot;two&quot;
   species  (human)        #FIXED &quot;human&quot;&gt;
</pre>
<p>Each attribute definition is stored a separate AttDef node. The AttDef nodes can be retrieved with getAttDef and added with addAttDef. (The AttDef nodes are stored in a NamedNodeMap internally.)</p> <h3>METHODS</h3>
<dl> 
<dt>getName</dt> 
<dd>Returns the Element tagName.</dd> 
<dt>getAttDef (attrName)</dt> 
<dd>Returns the AttDef node for the attribute with the specified name.</dd> 
<dt>addAttDef (attrName, type, default, [ fixed ])</dt> 
<dd>Adds a AttDef node for the attribute with the specified name. <p>Parameters: <br/> <i>attrName</i> the attribute name. <br/> <i>type</i> the attribute type (e.g. &quot;CDATA&quot; or &quot;(male|female)&quot;.) <br/> <i>default</i> the default value enclosed in quotes (!), the string #IMPLIED or <br/> the string #REQUIRED. <br/> <i>fixed</i> whether the attribute is '#FIXED' (default is 0.)</p> </dd>
</dl>
