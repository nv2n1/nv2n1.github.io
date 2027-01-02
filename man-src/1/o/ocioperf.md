---
title: "ocioperf(1)"
name: "ocioperf"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocioperf/"
description: "ocioperf – apply and measure a color transformation processing"
---

<p>ocioperf – apply and measure a color transformation processing</p> <h2>DESCRIPTION</h2>
<p>ocioperf <b>--</b> apply and measure a color transformation processing</p>
<p>usage: ocioperf [options] <b>--image</b> inputimage</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display the help and exit</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display some general information</dd> 
<dt><b>--test</b> %d</dt> 
<dd>Define the type of processing to measure: 0 means on the complete image (the default), 1 is line-by-line, 2 is pixel-per-pixel and <b>-1</b> performs all the test types</dd> 
<dt><b>--transform</b> %s</dt> 
<dd>Provide the transform file to apply on the image</dd> 
<dt><b>--colorspaces</b> %s %s</dt> 
<dd>Provide the input and output color spaces to apply on the image</dd> 
<dt><b>--displayview</b> %s %s %s</dt> 
<dd>Provide the input and (display, view) pair to apply on the image</dd> 
<dt><b>--image</b> %s</dt> 
<dd>Provide the filepath of the image to process</dd> 
<dt><b>--iter</b> %d</dt> 
<dd>Provide the number of iterations on the processing. Default is 10</dd> 
<dt><b>--out</b> %s</dt> 
<dd>Provide an output bit-depth (auto, ui16, f32) where auto preserves the input bit-depth</dd> 
<dt><b>--nocache</b></dt> 
<dd>Bypass all caches</dd>
</dl>
