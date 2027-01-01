---
title: "PDF::API2::Resource::XObject::Image::TIFF(3)"
name: "pdf-api2-resource-xobject-image-tiff"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-xobject-image-tiff/"
description: "PDF::API2::Resource::XObject::Image::TIFF – TIFF image support"
---

<p>PDF::API2::Resource::XObject::Image::TIFF – TIFF image support</p> <h2>METHODS</h2>
<dl> 
<dt>$res = PDF::API2::Resource::XObject::Image::TIFF-&gt;new $pdf, $file [, $name]</dt> 
<dd>Returns a tiff-image object.</dd> 
<dt>$value = $tif-&gt;tiffTag $tag</dt> 
<dd>returns the value of the internal tiff-tag. <p><b>Useful Tags:</b></p>  <pre>    imageDescription, imageId (strings)
    xRes, yRes (dpi; pixel/cm if resUnit==3)
    resUnit
    </pre> </dd>
</dl>
