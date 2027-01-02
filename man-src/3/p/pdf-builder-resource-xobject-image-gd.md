---
title: "PDF::Builder::Resource::XObject::Image::GD(3)"
name: "pdf-builder-resource-xobject-image-gd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-image-gd/"
description: "PDF::Builder::Resource::XObject::Image::GD – Support routines for Graphics Development image library"
---

<p>PDF::Builder::Resource::XObject::Image::GD – Support routines for Graphics Development image library</p>
<p>Inherits from PDF::Builder::Resource::XObject::Image</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $res = PDF::Builder::Resource::XObject::Image::GD-&gt;new($pdf, $file, %opts)
</pre>

<p>Options:</p><dl> 
<dt>'name' =&gt; 'string'</dt> 
<dd>This is the name you can give for the GD image object. The default is Dxnnnn.</dd> 
<dt>'lossless' =&gt; 1</dt> 
<dd>Use lossless compression.</dd>
</dl> <p>An image object is created from GD input. Note that this should be invoked from Builder.pm's method.</p>
