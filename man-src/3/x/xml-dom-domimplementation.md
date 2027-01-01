---
title: "XML::DOM::DOMImplementation(3)"
name: "xml-dom-domimplementation"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-domimplementation/"
description: "XML::DOM::DOMImplementation – Information about XML::DOM implementation"
---

<p>XML::DOM::DOMImplementation – Information about XML::DOM implementation</p> <h2>DESCRIPTION</h2>
<p>The DOMImplementation interface provides a number of methods for performing operations that are independent of any particular instance of the document object model.</p>
<p>The DOM Level 1 does not specify a way of creating a document instance, and hence document creation is an operation specific to an implementation. Future Levels of the DOM specification are expected to provide methods for creating documents directly.</p> <h3>METHODS</h3>
<dl> 
<dt>hasFeature (feature, version)</dt> 
<dd>Returns 1 if and only if feature equals &quot;XML&quot; and version equals &quot;1.0&quot;.</dd>
</dl>
