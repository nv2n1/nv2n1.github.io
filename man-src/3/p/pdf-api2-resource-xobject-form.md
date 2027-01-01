---
title: "PDF::API2::Resource::XObject::Form(3)"
name: "pdf-api2-resource-xobject-form"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-xobject-form/"
description: "PDF::API2::Resource::XObject::Form – Base class for external form objects"
---

<p>PDF::API2::Resource::XObject::Form – Base class for external form objects</p> <h2>METHODS</h2>
<dl> 
<dt>$form = PDF::API2::Resource::XObject::Form-&gt;new($pdf)</dt> 
<dd>Creates a form resource.</dd> 
<dt>($llx, $lly, $urx, $ury) = $form-&gt;bbox($llx, $lly, $urx, $ury)</dt> 
<dd>Get or set the coordinates of the form object's bounding box</dd> 
<dt>$resource = $form-&gt;resource($type, $key)</dt> 
 
<dt>$form-&gt;resource($type, $key, $object, $force)</dt> 
<dd>Get or add a resource required by the form's contents, such as a Font, XObject, ColorSpace, etc. <p>By default, an existing $key will not be overwritten. Set $force to override this behavior.</p> </dd>
</dl>
