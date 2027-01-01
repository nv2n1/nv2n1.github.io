---
title: "PDF::API2::Resource::XObject::Image(3)"
name: "pdf-api2-resource-xobject-image"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-xobject-image/"
description: "PDF::API2::Resource::XObject::Image – Base class for external raster image objects"
---

<p>PDF::API2::Resource::XObject::Image – Base class for external raster image objects</p> <h2>METHODS</h2>
<dl> 
<dt>$image = PDF::API2::Resource::XObject::Image-&gt;new($pdf, $name)</dt> 
<dd>Returns an image resource object.</dd> 
<dt>$width = $image-&gt;width($width)</dt> 
<dd>Get or set the width value for the image object.</dd> 
<dt>$height = $image-&gt;height($height)</dt> 
<dd>Get or set the height value for the image object.</dd> 
<dt>$image-&gt;smask($xobject)</dt> 
<dd>Set the soft-mask image object.</dd> 
<dt>$image-&gt;mask(@color_range)</dt> 
 
<dt>$image-&gt;mask($xobject)</dt> 
<dd>Set the mask to an image mask XObject or an array containing a range of colors to be applied as a color key mask.</dd> 
<dt>$image-&gt;colorspace($name)</dt> 
 
<dt>$image-&gt;colorspace($array)</dt> 
<dd>Set the color space used by the image. Depending on the color space, this will either be just the name of the color space, or it will be an array containing the color space and any required parameters. <p>If passing an array, parameters must already be encoded as PDF objects. The array itself may also be a PDF object. If not, one will be created.</p> </dd> 
<dt>$image-&gt;bits_per_component($integer)</dt> 
<dd>Set the number of bits used to represent each color component.</dd>
</dl>
