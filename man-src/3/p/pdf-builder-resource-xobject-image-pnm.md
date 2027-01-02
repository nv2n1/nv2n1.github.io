---
title: "PDF::Builder::Resource::XObject::Image::PNM(3)"
name: "pdf-builder-resource-xobject-image-pnm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-image-pnm/"
description: "PDF::Builder::Resource::XObject::Image::PNM – Support routines for PNM (Portable aNy Map) image library"
---

<p>PDF::Builder::Resource::XObject::Image::PNM – Support routines for PNM (Portable aNy Map) image library</p>
<p>Inherits from PDF::Builder::Resource::XObject::Image</p> <h3>METHODS</h3> <h3>new</h3>
<pre>    $res = PDF::Builder::Resource::XObject::Image::PNM-&gt;new($pdf, $file, %opts)
</pre>

<p>Options:</p><dl> 
<dt>'name' =&gt; 'string'</dt> 
<dd>This is the name you can give for the PNM image object. The default is Nxnnnn.</dd> 
<dt>'compress' =&gt; 1</dt> 
<dd>This is the compression you can give for the PNM image object. Any value will cause the use of <i>Flate</i> compression, otherwise (&quot;compress&quot; not given), <i>ASCIIHexDecode</i> is used.</dd>
</dl> 
<p>Returns an image in the PDF. PNM types 1 (ASCII/plain bi-level/PBM), 2 (ASCII/plain grayscale/PGM), 3 (ASCII/plain RGB/PPM), 4 (binary/raw bi-level/PBM), 5 (binary/raw grayscale/PGM), and 6 (binary/raw RGB/PPM) are supported.</p>
<p>For bi-level, only values 0/1 (white/black) are supported. For grayscale, the maximum sample (full white) may be anything from 1 to 65535, with 0 being full black. If the maximum sample value is 255 or smaller, one byte of raw binary data per pixel, otherwise two bytes. For RGB, each sample (full-on of that color) may be anything from 1 to 65535 (the same maximum for all three colors), with 0 being full black. If the maximum sample value is 255 or smaller, three bytes of raw binary data per pixel, otherwise six bytes.</p>
<p>Remember that you need to use Builder.pm's image_pnm method to use this functionality.</p>
