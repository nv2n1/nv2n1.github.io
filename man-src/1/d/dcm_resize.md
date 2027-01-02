---
title: "dcm_resize(1)"
name: "dcm_resize"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_resize/"
description: "dcm_resize – Resize a DICOM image"
---

<p>dcm_resize – Resize a DICOM image 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_resize [-b] [-c cols] [-r rows] [-t] [-v] input output</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_resize</i> resizes the number of rows and/or columns in a DICOM image. Differencs are printed to the standard output.</p>
 <h2>OPTIONS</h2>
<p><i>dcm_resize</i> accepts the following options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Input files are stored in big-endian byte order</dd> 
<dt><b>-c</b></dt> 
<dd>New number of columns in image</dd> 
<dt><b>-r</b></dt> 
<dd>New number of rows in image</dd> 
<dt><b>-t</b></dt> 
<dd>Read file assuming DICOM Part 10 format</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode</dd> 
<dt><b>input output</b></dt> 
<dd>Input and output files</dd>
</dl>
