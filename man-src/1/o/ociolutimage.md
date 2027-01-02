---
title: "ociolutimage(1)"
name: "ociolutimage"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ociolutimage/"
description: "ociolutimage – convert a 3D LUT to or from an image"
---

<p>ociolutimage – convert a 3D LUT to or from an image</p> <h2>DESCRIPTION</h2>
<p>ociolutimage <b>--</b> Convert a 3D LUT to or from an image</p>
<p>usage: ociolutimage [options] &lt;OUTPUTFILE.LUT&gt;</p>
<p>example: ociolutimage <b>--generate</b> <b>--output</b> lut.exr example: ociolutimage <b>--extract</b> <b>--input</b> lut.exr <b>--output</b> output.spi3d</p>
<dl> 
<dt><b>--generate</b></dt> 
<dd>Generate a lattice image</dd> 
<dt><b>--extract</b></dt> 
<dd>Extract a 3D LUT from an input image</dd> 
<dt><b>--cubesize</b> %d</dt> 
<dd>Size of the cube (default: 32)</dd> 
<dt><b>--maxwidth</b> %d</dt> 
<dd>Specify maximum width of the image (default: 2048)</dd> 
<dt><b>--input</b> %s</dt> 
<dd>Specify the input filename</dd> 
<dt><b>--output</b> %s</dt> 
<dd>Specify the output filename</dd> 
<dt><b>--config</b> %s</dt> 
<dd>.ocio configuration file (default: $OCIO)</dd> 
<dt><b>--colorconvert</b> %s %s</dt> 
<dd>Apply a color space conversion to the image.</dd>
</dl>
