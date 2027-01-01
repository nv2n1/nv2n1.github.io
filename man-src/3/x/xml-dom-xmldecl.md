---
title: "XML::DOM::XMLDecl(3)"
name: "xml-dom-xmldecl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-xmldecl/"
description: "XML::DOM::XMLDecl – XML declaration in XML::DOM"
---

<p>XML::DOM::XMLDecl – XML declaration in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::XMLDecl extends XML::DOM::Node, but is not part of the DOM Level 1 specification.</p>
<p>It contains the XML declaration, e.g.</p>

<pre> &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-16&quot; standalone=&quot;yes&quot;?&gt;
</pre>
<p>See also XML::DOM::Document::getXMLDecl.</p> <h3>METHODS</h3>
<dl> 
<dt>getVersion and setVersion (version)</dt> 
<dd>Returns and sets the XML version. At the time of this writing the version should always be &quot;1.0&quot;</dd> 
<dt>getEncoding and setEncoding (encoding)</dt> 
<dd>undef may be specified for the encoding value.</dd> 
<dt>getStandalone and setStandalone (standalone)</dt> 
<dd>undef may be specified for the standalone value.</dd>
</dl>
