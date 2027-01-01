---
title: "PDF::API2::Resource::ColorSpace(3)"
name: "pdf-api2-resource-colorspace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-colorspace/"
description: "PDF::API2::Resource::ColorSpace – Base class for PDF color spaces"
---

<p>PDF::API2::Resource::ColorSpace – Base class for PDF color spaces</p> <h2>METHODS</h2>
<dl> 
<dt>$cs = PDF::API2::Resource::ColorSpace-&gt;new $pdf, $key, %parameters</dt> 
<dd>Returns a new colorspace object. base class for all colorspaces.</dd> 
<dt>$name = $res-&gt;name $name</dt> 
<dd>Returns or sets the Name of the resource.</dd> 
<dt>@param = $cs-&gt;param @param</dt> 
<dd>Returns properly formatted color-parameters based on the colorspace.</dd>
</dl>
