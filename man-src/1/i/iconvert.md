---
title: "iconvert(1)"
name: "iconvert"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iconvert/"
description: "iconvert – copy images with format conversions and other alterations"
---

<p><b>iconvert -- copy images with format conversions and other alterations</b> <b></b><b></b></p> <h2>SYNOPSIS</h2>
<pre><code>Usage:  iconvert [options] inputfile outputfile
 or:  iconvert --inplace [options] file...
  %*</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of the OpenImageIO (http://www.openimageio.org) tool suite. Detailed documentation is available in pdf format with the OpenImageIO distribution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--help</b></b></dt> 
<dd>Print help message</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose status messages</dd> 
<dt><b><b>--threads</b> NTHREADS</b></dt> 
<dd>Number of threads (default 0 = #cores)</dd> 
<dt><b><b>-d</b> TYPE</b></dt> 
<dd>Set the output data format to one of:uint8, sint8, uint10, uint12, uint16, sint16, half, float, double</dd> 
<dt><b><b>-g</b> GAMMA</b></dt> 
<dd>Set gamma correction (default = 1.0)</dd> 
<dt><b><b>--tile</b> WIDTH HEIGHT</b></dt> 
<dd>Output as a tiled image</dd> 
<dt><b><b>--scanline</b></b></dt> 
<dd>Output as a scanline image</dd> 
<dt><b><b>--compression</b> METHOD</b></dt> 
<dd>Set the compression method (default = same as input). Note: may be in the form &quot;name:quality&quot; <b>--quality</b> %d</dd> 
<dt><b><b>--no-copy-image</b></b></dt> 
<dd>Do not use ImageOutput copy_image functionality (dbg)</dd> 
<dt><b><b>--adjust-time</b></b></dt> 
<dd>Adjust file times to match DateTime metadata</dd> 
<dt><b><b>--caption</b> TEXT</b></dt> 
<dd>Set caption (ImageDescription)</dd> 
<dt><b><b>--keyword</b> NAME</b></dt> 
<dd>Add a keyword</dd> 
<dt><b><b>--clear-keywords</b></b></dt> 
<dd>Clear keywords</dd> 
<dt><b><b>--attrib</b> NAME VALUE</b></dt> 
<dd>Set a string attribute</dd> 
<dt><b><b>--orientation</b> ORIENT</b></dt> 
<dd>Set the orientation</dd> 
<dt><b><b>--rotcw</b></b></dt> 
<dd>Rotate 90 deg clockwise</dd> 
<dt><b><b>--rotccw</b></b></dt> 
<dd>Rotate 90 deg counter-clockwise</dd> 
<dt><b><b>--rot180</b></b></dt> 
<dd>Rotate 180 deg</dd> 
<dt><b><b>--inplace</b></b></dt> 
<dd>Do operations in place on images</dd> 
<dt><b><b>--sRGB</b></b></dt> 
<dd>This file is in sRGB color space</dd> 
<dt><b><b>--separate</b></b></dt> 
<dd>Force planarconfig separate</dd> 
<dt><b><b>--contig</b></b></dt> 
<dd>Force planarconfig contig</dd> 
<dt><b><b>--no-clobber</b></b></dt> 
<dd>Do not overwrite existing files</dd>
</dl>
