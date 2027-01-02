---
title: "PDF::Builder::Resource::XObject::Image::TIFF(3)"
name: "pdf-builder-resource-xobject-image-tiff"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-image-tiff/"
description: "PDF::Builder::Resource::XObject::Image::TIFF – TIFF image support"
---

<p>PDF::Builder::Resource::XObject::Image::TIFF – TIFF image support</p>
<p>Inherits from PDF::Builder::Resource::XObject::Image</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $res = PDF::Builder::Resource::XObject::Image::TIFF-&gt;new($pdf, $file, %opts)
</pre>

<p>Returns a TIFF-image object.</p><p>If the Graphics::TIFF package is installed, the TIFF_GT library will be used instead of the TIFF library. In such a case, use of the TIFF library may be forced via the &quot;nouseGT&quot; flag (see Builder documentation for image_tiff()).</p>
<p>Options:</p>
<dl> 
<dt>'name' =&gt; 'string'</dt> 
<dd>This is the name you can give for the TIFF image object. The default is Ixnnnn.</dd>
</dl> <p>Remember that you need to use the Builder.pm method image_tiff in order to display a TIFF file.</p> <h3>usesLib</h3>
<pre>    $mode = $tif-&gt;usesLib()
</pre>

<p>Returns 1 if Graphics::TIFF installed and used, 0 if not installed, or -1 if installed but not used (nouseGT option given to &quot;image_tiff&quot;).</p><p><b>Caution:</b> this method can only be used <i>after</i> the image object has been created. It can't tell you whether Graphics::TIFF is available in advance of actually using it, in case you want to use some functionality available only in TIFF_GT. See the &lt;PDF::Builder&gt; <b>LA_GT()</b> call if you need to know in advance.</p> <h3>tiffTag</h3>
<pre>    $value = $tif-&gt;tiffTag($tag)
</pre>

<p>returns the value of the internal tiff-tag.</p><p><b>Useful Tags:</b></p>

<pre>    imageDescription, imageId (strings)
    xRes, yRes (dpi; pixel/cm if resUnit==3)
    resUnit
</pre>
