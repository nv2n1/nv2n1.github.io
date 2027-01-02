---
title: "PDF::Builder::Resource::XObject::Form::BarCode(3)"
name: "pdf-builder-resource-xobject-form-barcode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-form-barcode/"
description: "PDF::Builder::Resource::XObject::Form::BarCode – Base class for one-dimensional barcodes"
---

<p>PDF::Builder::Resource::XObject::Form::BarCode – Base class for one-dimensional barcodes</p>
<p>Inherits from PDF::Builder::Resource::XObject::Form::Hybrid</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $barcode = PDF::Builder::Resource::XObject::Form::BarCode-&gt;new($pdf, %options)
</pre>

<p>Creates a barcode form resource.</p> <h3>width</h3>
<pre>    $width = $barcode-&gt;width()
</pre>

<p>Returns the width of the bar code.</p> <h3>height</h3>
<pre>    $height = $barcode-&gt;height()
</pre>

<p>Returns the height of the bar code.</p>
