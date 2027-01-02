---
title: "ocioconvert(1)"
name: "ocioconvert"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocioconvert/"
description: "ocioconvert – apply colorspace transform to an image"
---

<p>ocioconvert – apply colorspace transform to an image</p> <h2>DESCRIPTION</h2>
<p>ocioconvert <b>--</b> apply colorspace transform to an image</p>
<p>usage: ocioconvert [options] inputimage inputcolorspace outputimage outputcolorspace</p>
<dl> 
 
<dd>or: ocioconvert [options] <b>--lut</b> lutfile inputimage outputimage or: ocioconvert [options] <b>--view</b> inputimage inputcolorspace outputimage displayname viewname</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--lut</b></dt> 
<dd>Convert using a LUT rather than a config file</dd> 
<dt><b>--view</b></dt> 
<dd>Convert to a (display,view) pair rather than to an output color space</dd> 
<dt><b>--gpu</b></dt> 
<dd>Use GPU color processing instead of CPU (CPU is the default)</dd> 
<dt><b>--gpulegacy</b></dt> 
<dd>Use the legacy (i.e. baked) GPU color processing instead of the CPU one (<b>--gpu</b> is ignored)</dd> 
<dt><b>--gpuinfo</b></dt> 
<dd>Output the OCIO shader program</dd> 
<dt><b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>-v</b></dt> 
<dd>Display general information</dd>
</dl> <h3>OpenImageIO options:</h3>
<dl> 
<dt><b>--float-attribute</b> %L</dt> 
<dd>&quot;name=float&quot; pair defining OIIO float attribute for outputimage</dd> 
<dt><b>--int-attribute</b> %L</dt> 
<dd>&quot;name=int&quot; pair defining OIIO int attribute for outputimage</dd> 
<dt><b>--string-attribute</b> %L</dt> 
<dd>&quot;name=string&quot; pair defining OIIO string attribute for outputimage</dd> 
<dt><b>--croptofull</b></dt> 
<dd>Crop or pad to make pixel data region match the &quot;full&quot; region</dd> 
<dt><b>--ch</b> %s</dt> 
<dd>Select channels (e.g., &quot;2,3,4&quot;)</dd>
</dl>
