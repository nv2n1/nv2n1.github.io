---
title: "PDF::Builder::Resource::ColorSpace(3)"
name: "pdf-builder-resource-colorspace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-colorspace/"
description: "PDF::Builder::Resource::ColorSpace – Base class for PDF color spaces"
---

<p>PDF::Builder::Resource::ColorSpace – Base class for PDF color spaces</p>
<p>Inherits from PDF::Builder::Basic::PDF::Array</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $cs = PDF::Builder::Resource::ColorSpace-&gt;new($pdf, $key, %opts)
</pre>

<p>Returns a new colorspace object, base class for all colorspaces.</p> <h3>name</h3>
<pre>    $name = $res-&gt;name($name) # Set
    $name = $res-&gt;name() # Get
</pre>

<p>Returns or sets the Name of the resource.</p> <h3>param</h3>
<pre>    @param = $cs-&gt;param(@param)
</pre>

<p>Returns properly formatted color-parameters based on the colorspace.</p>
