---
title: "pfscolortransform(1)"
name: "pfscolortransform"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfscolortransform/"
description: "pfscolortransform – Apply color calibration using user provided matrix file."
---

<p>pfscolortransform – Apply color calibration using user provided matrix file.</p> <h2>SYNOPSIS</h2>
<pre><code>pfscolortransform (--xyzrgb matrix-file | --rgbxyz matrix-file) [--transpose]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to calibrate colours using a calibration matrix supplied in a text file. The command is intended for linearized (not gamma corrected) color spaces. The matrix should be 3x3 and it should transform from CIE XYZ to ITU rec. 709 RGB (sRGB primaries but linear, no gamma) or from the same RGB to CIE XYZ (see options below). The text file should contain three rows with numbers separated by a comma, for example:</p>

<dl> 
 
<dd>0.0292,0.0126,0.0009</dd> 
 
<dd>0.0052,0.0340,-0.0049</dd> 
 
<dd>0.0055,-0.0059,0.0409</dd>
</dl>
<p>If the --<b>xyzrgb</b> is supplied, the pixel values are color-transformed as follows:</p>
<dl> 
 
<dd>[RGB]' = M * [XYZ]</dd>
</dl>
<p>where ' is matrix transposition, * is matrix multiplication, RGB is a vector of RGB values and XYZ is the vector of CIE XYZ trichromatic values. If the --<b>rgbxyz</b> is supplied, the pixel values are color-transformed as follows:</p>
<dl> 
 
<dd>[XYZ]' = M * [RGB]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--<b>xyzrgb</b> matrix-file, -<b>x</b> matrix-file</dt> 
<dd>User provided matrix is a conversion matrix to convert from XYZ to RGB color space.</dd> 
<dt>--<b>rgbxyz</b> matrix-file, -<b>r</b> matrix-file</dt> 
<dd>User provided matrix is a conversion matrix to convert from RGB to XYZ color space.</dd> 
<dt>--<b>transpose, -</b><b>t</b></dt> 
<dd>Take transpose of provided matrix file.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfscolortransform -x matrix.txt | pfsout memorial_gc.ppm</dt> 

<dd>Color calibrate memorial image with matrix in matrix.txt file and save to memorial_gc.ppm.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsdisplayfunction</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
