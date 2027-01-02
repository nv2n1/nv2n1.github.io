---
title: "Barcode::ZBar::Image(3)"
name: "barcode-zbar-image"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-zbar-image/"
description: "Barcode::ZBar::Image – image object to scan for bar codes"
---

<p>Barcode::ZBar::Image – image object to scan for bar codes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Barcode::ZBar;
    
    my $image = Barcode::ZBar::Image-&gt;new();
    $image-&gt;set_format('422P');
    $image-&gt;set_size(114, 80);
    $image-&gt;set_data($raw_bits);
    
    my @symbols = $image-&gt;get_symbols();</code></pre><h2>DESCRIPTION</h2>
<p>Barcode::ZBar::Image is used to pass images to the bar code scanner. It wraps raw image data with the meta-data required to interpret it (size, pixel format, etc)</p> <h3>Image Formats</h3>
<p>Image data formats are represented by (relatively) standard &quot;Four Character Codes&quot; (fourcc), represented by four character strings in Perl. A list of supported formats is available on the project wiki.</p>
<p>Examples:</p>
<ul> <li>'GREY' - single 8bpp intensity plane</li> <li>'BGR3' - 24bpp packed RGB component format</li> <li>'YUYV' - 12bpp packed luminance/chrominance (YCbCr) format</li>
</ul> <h2>REFERENCE</h2> <h3>Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new Barcode::ZBar::Image object. The size, pixel format and data must be defined before the object may be used.</dd> 
<dt><b>get_format()</b></dt> 
 
<dt>set_format(<i>format</i>)</dt> 
<dd>Return/specify the fourcc code corresponding to the image pixel format.</dd> 
<dt><b>get_sequence()</b></dt> 
 
<dt>set_sequence(<i>seq_num</i>)</dt> 
<dd>Return/specify the video frame or page number associated with the image.</dd> 
<dt><b>get_size()</b></dt> 
 
<dt>set_size(<i>width</i>, <i>height</i>)</dt> 
<dd>Return/specify the (<i>width</i>, <i>height</i>) image size tuple.</dd> 
<dt><b>get_data()</b></dt> 
 
<dt>set_data(<i>raw</i>)</dt> 
<dd>Return/specify the raw image data as a binary string.</dd> 
<dt><b>get_symbols()</b></dt> 
<dd>Return a list of scanned Barcode::ZBar::Symbol results attached to this image.</dd> 
<dt>convert_resize(<i>format</i>, <i>width</i>, <i>height</i>)</dt> 
 
<dt>convert(<i>format</i>)</dt> 
<dd>Return a new Barcode::ZBar::Image object converted to the indicated fourcc format. Returns &quot;undef&quot; if the conversion is not supported. Conversion complexity ranges from CPU intensive to trivial depending on the formats involved. Note that only a few conversions retain color information. convert actually calls convert_resize using the source width and height.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Barcode::ZBar, Barcode::ZBar::Image, Barcode::ZBar::Symbol</p>
<p><b><a href="/docs/linux/man/1-zbarimg/">zbarimg</a></b>(1), <b><a href="/docs/linux/man/1-zbarcam/">zbarcam</a></b>(1)</p>
<p>http://zbar.sf.net</p> <h2>AUTHOR</h2>
<p>Jeff Brown, &lt;spadix@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2010 (c) Jeff Brown &lt;spadix@users.sourceforge.net&gt;</p>
<p>The ZBar Bar Code Reader is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
