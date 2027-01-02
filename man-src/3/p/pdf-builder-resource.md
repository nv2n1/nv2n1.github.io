---
title: "PDF::Builder::Resource(3)"
name: "pdf-builder-resource"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource/"
description: "PDF::Builder::Resource – Base class for PDF resources"
---

<p>PDF::Builder::Resource – Base class for PDF resources</p>
<p>Inherits from PDF::Builder::Basic::PDF::Dict</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $resource = PDF::Builder::Resource-&gt;new($pdf, $name)
</pre>

<p>Returns a resource object.</p> <h3>name</h3>
<pre>    $name = $resource-&gt;name() # Get
    $resource-&gt;name($name) # Set
</pre>

<p>Get or set the name of the resource.</p>
