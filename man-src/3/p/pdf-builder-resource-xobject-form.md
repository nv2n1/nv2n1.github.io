---
title: "PDF::Builder::Resource::XObject::Form(3)"
name: "pdf-builder-resource-xobject-form"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-form/"
description: "PDF::Builder::Resource::XObject::Form – Base class for external form objects"
---

<p>PDF::Builder::Resource::XObject::Form – Base class for external form objects</p>
<p>Inherits from PDF::Builder::Resource::XObject</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $form = PDF::Builder::Resource::XObject::Form-&gt;new($pdf)
</pre>

<p>Creates a form resource.</p> <h3>bbox</h3>
<pre>    ($llx, $lly, $urx, $ury) = $form-&gt;bbox($llx, $lly, $urx, $ury)
</pre>

<p>Get or set the coordinates of the form object's bounding box.</p> <h3>resource</h3>
<pre>    $resource = $form-&gt;resource($type, $key)
    $form-&gt;resource($type, $key, $object, $force)
</pre>

<p>Get or add a resource required by the form's contents, such as a Font, XObject, ColorSpace, etc.</p><p>By default, an existing $key will not be overwritten. Set $force to override this behavior.</p>
