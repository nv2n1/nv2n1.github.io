---
title: "PDF::Builder::Resource::XObject(3)"
name: "pdf-builder-resource-xobject"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject/"
description: "PDF::Builder::Resource::XObject – Base class for external objects"
---

<p>PDF::Builder::Resource::XObject – Base class for external objects</p>
<p>Inherits from PDF::Builder::Resource</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $xobject = PDF::Builder::Resource::XObject-&gt;new($pdf, $name)
</pre>

<p>Creates an XObject resource.</p> <h3>subtype</h3>
<pre>    $type = $xobject-&gt;subtype($type)
</pre>

<p>Get or set the Subtype of the XObject resource.</p>
