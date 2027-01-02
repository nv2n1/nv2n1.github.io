---
title: "PDF::Builder::Resource::XObject::Image::TIFF_GT(3)"
name: "pdf-builder-resource-xobject-image-tiff_gt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-image-tiff_gt/"
description: "PDF::Builder::Resource::XObject::Image::TIFF_GT – TIFF image support (Graphics::TIFF enabled)"
---

<p>PDF::Builder::Resource::XObject::Image::TIFF_GT – TIFF image support (Graphics::TIFF enabled)</p>
<p>Inherits from PDF::Builder::Resource::XObject::Image</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $res = PDF::Builder::Resource::XObject::Image::TIFF_GT-&gt;new($pdf, $file, %opts)
</pre>

<p>Returns a TIFF-image object. $pdf is the PDF object being added to, $file is the input TIFF file, and the optional $name of the new parent image object defaults to IxAAA.</p><p>If the Graphics::TIFF package is installed, and its use is not suppressed via the &quot;nouseGT&quot; flag (see Builder documentation for &quot;image_tiff&quot;), the TIFF_GT library will be used. Otherwise, the TIFF library will be used instead.</p>
<p>Options:</p>
<dl> 
<dt>'notrans' =&gt; 1</dt> 
<dd>Ignore any alpha layer (transparency) and make the image fully opaque.</dd> 
<dt>'name' =&gt; 'string'</dt> 
<dd>This is the name you can give for the TIFF image object. The default is Ixnnnn.</dd>
</dl> <p>TIFF support (when using Graphics::TIFF) is for &quot;PhotometricInterpretation&quot; values of 0 (bilevel/gray, white is 0), 1 (bilevel/gray, black is 0), 2 (RGB), and 3 (Palette color). It currently does <i>not</i> support 4 (transparency mask), 5 (separated CMYK), 6 (YCbCr), 8 (CIELab), or higher. There is limited support for an Alpha (transparency) channel (due to extremely limited test cases). Some tags are not supported, and a PlanarConfiguration of 2 is unknown until we get some test cases.</p>
<p>Some applications seem to take odd liberties with TIFF tags, such as adding a SamplePerPixel without specifying ExtraSamples type. In such cases, we treat one extra sample (not otherwise defined) as an Alpha channel, and hope for the best!</p>
<p>If there are invalid tags or field values within a tag, the Graphics::TIFF library will attempt to pop-up a warning dialog, rather than just ignoring invalid things. If we can find a switch to disable this behavior, we will look into adding it as an option. According to Graphic::TIFF's owner (ticket RT 133955), this is coming directly from libtiff (as write to STDERR), so he can't do anything about it!</p>
<p>Finally, while Graphics::TIFF does not directly support passing in a filehandle (usually a GLOB), PDF::Builder will attempt to detect this issue and write the content (from the filehandle) to a temporary file, and pass that in as a normal file. Some operating systems appear to have trouble erasing this temporary file, so be aware that such files may build up over time!</p> <h3>usesLib</h3>
<pre>    $mode = $tif-&gt;usesLib()
</pre>

<p>Returns 1 if Graphics::TIFF installed and used, 0 if not installed, or -1 if installed but not used (nouseGT option given to &quot;image_tiff&quot;).</p><p><b>Caution:</b> this method can only be used <i>after</i> the image object has been created. It can't tell you whether Graphics::TIFF is available in advance of actually using it, in case you want to use some functionality available only in TIFF_GT. See the PDF::Builder <b>LA_GT()</b> call if you need to know in advance.</p>
