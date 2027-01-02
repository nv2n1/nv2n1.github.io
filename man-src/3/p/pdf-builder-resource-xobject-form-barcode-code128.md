---
title: "PDF::Builder::Resource::XObject::Form::BarCode::code128(3)"
name: "pdf-builder-resource-xobject-form-barcode-code128"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-form-barcode-code128/"
description: "PDF::Builder::Resource::XObject::Form::BarCode::code128 – Code 128 and EAN-128 barcode support"
---

<p>PDF::Builder::Resource::XObject::Form::BarCode::code128 – Code 128 and EAN-128 barcode support</p>
<p>Inherits from PDF::Builder::Resource::XObject::Form::BarCode</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $res = PDF::Builder::Resource::XObject::Form::BarCode::code128-&gt;new($pdf, %options)
</pre>

<p>Returns a code128 object. Use 'ean' option to encode using EAN128 mode. Note that this should be invoked via the Builder.pm method!</p>
