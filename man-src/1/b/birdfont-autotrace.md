---
title: "birdfont-autotrace(1)"
name: "birdfont-autotrace"
section: "1"
letter: "b"
url: "/docs/linux/man/1-birdfont-autotrace/"
description: "birdfont-autotrace – Convert raster image to vector graphics"
---

<p>birdfont-autotrace – Convert raster image to vector graphics</p> <h2>SYNOPSIS</h2>
<pre><code>birdfont-import birdfont-file svg-files ...</code></pre><h2>DESCRIPTION</h2>
<p>birdfont-autotrace birdfont-autotrace will generate SVG files from raster images. For an image with the name example.png will a file with the name example.svg be generated.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c, --cutoff</dt> 
<dd>brightness cutoff, from 0.001 to 2, the default value is 1</dd> 
<dt>-d, --details</dt> 
<dd>details, from 0.001 to 9.999, the default value is 1</dd> 
<dt>-h, --help</dt> 
<dd>print help message</dd> 
<dt>-q, --quadratic</dt> 
<dd>use quadratic control points instead of cubic control points.</dd> 
<dt>-s, --simplification</dt> 
<dd>path simplification, from 0.001 to 1, the default value is 0.5  </dd>
</dl> <h2>AUTHOR</h2>
<p>Johan Mattsson</p>
