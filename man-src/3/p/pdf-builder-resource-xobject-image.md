---
title: "PDF::Builder::Resource::XObject::Image(3)"
name: "pdf-builder-resource-xobject-image"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-image/"
description: "PDF::Builder::Resource::XObject::Image – Base class for external raster image objects"
---

<p>PDF::Builder::Resource::XObject::Image – Base class for external raster image objects</p>
<p>Inherits from PDF::Builder::Resource::XObject</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $image = PDF::Builder::Resource::XObject::Image-&gt;new($pdf, $name)
</pre>

<p>Returns an image resource object.</p> <h3>width</h3>
<pre>    $width = $image-&gt;width()
</pre>

<p>Get the width (in points) of the image object.</p><p><b>Note</b> that this function also has the ability to <i>set</i> the width, by giving the new width (in points), but it appears that it never worked correctly. The <i>set</i> capability has been <b>deprecated</b>, and may be removed soon, unless it is found to be needed for an &lt;img&gt; tag in column(). If you are using the width() method in some manner to <i>set</i> the image width, please let us know, so we can plan to keep it enabled!</p> <h3>height</h3>
<pre>    $height = $image-&gt;height()
</pre>

<p>Get the height (in points) of the image object.</p><p><b>Note</b> that this function also has the ability to <i>set</i> the height, by giving the new height (in points), but it appears that it never worked correctly. The <i>set</i> capability has been <b>deprecated</b>, and may be removed soon, unless it is found to be needed for an &lt;img&gt; tag in column(). If you are using the height() method in some manner to <i>set</i> the image height, please let us know, so we can plan to keep it enabled!</p> <h3>smask</h3>
<pre>    $image-&gt;smask($xobject)
</pre>

<p>Set the soft-mask image object.</p> <h3>mask</h3>
<pre>    $image-&gt;mask(@color_range)
    $image-&gt;mask($xobject)
</pre>

<p>Set the mask to an image mask XObject or an array containing a range of colors to be applied as a color key mask.</p> <h3>colorspace</h3>
<pre>    $image-&gt;colorspace($name)
    $image-&gt;colorspace($array)
</pre>

<p>Set the color space used by the image. Depending on the color space, this will either be just the name of the color space, or it will be an array containing the color space and any required parameters.</p><p>If passing an array, parameters must already be encoded as PDF objects. The array itself may also be a PDF object. If not, one will be created.</p> <h3>bits_per_component</h3>
<pre>    $image-&gt;bits_per_component($integer)
</pre>

<p>Set the number of bits used to represent each color component.</p>
