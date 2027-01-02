---
title: "ociomakeclf(1)"
name: "ociomakeclf"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ociomakeclf/"
description: "ociomakeclf – convert a LUT into CLF format and optionally add conversions from/to ACES2065-1 to make it an LMT."
---

<p>ociomakeclf – convert a LUT into CLF format and optionally add conversions from/to ACES2065-1 to make it an LMT.</p> <h2>DESCRIPTION</h2>
<p>ociomakeclf <b>--</b> Convert a LUT into CLF format and optionally add conversions from/to ACES2065-1 to make it an LMT.</p>
<dl> 
 
<dd>If the csc argument is used, the CLF will contain the transforms: [ACES2065-1 to CSC space] [the LUT] [CSC space to ACES2065-1].</dd>
</dl>
<p>usage: ociomakeclf inLutFilepath outLutFilepath <b>--csc</b> cscColorSpace</p>
<dl> 
<dt>or</dt> 
<dd>ociomakeclf inLutFilepath outLutFilepath</dd> 
<dt>or</dt> 
<dd>ociomakeclf <b>--list</b></dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display general information</dd> 
<dt><b>--measure</b></dt> 
<dd>Measure (in ms) the CLF write</dd> 
<dt><b>--list</b></dt> 
<dd>List of the supported CSC color spaces</dd> 
<dt><b>--csc</b> %s</dt> 
<dd>The color space that the input LUT expects and produces</dd>
</dl>
