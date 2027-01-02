---
title: "idiff(1)"
name: "idiff"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idiff/"
description: "idiff – compare two images"
---

<p><b>idiff -- compare two images</b> <b></b><b></b></p> <h2>SYNOPSIS</h2>
<pre><code>Usage: idiff [options] &lt;image1&gt; &lt;image2 | directory&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of the OpenImageIO (http://www.openimageio.org) tool suite. Detailed documentation is available in pdf format with the OpenImageIO distribution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--help</b></b></dt> 
<dd>Print help message</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version and exit</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose status messages</dd> 
<dt><b><b>-q</b></b></dt> 
<dd>Quiet (minimal messages)</dd> 
<dt><b><b>-a</b></b></dt> 
<dd>Compare all subimages/miplevels</dd>
</dl><p>Thresholding and comparison <i>options</i></p> <dl> 
<dt><b><b>-fail</b> VAL</b></dt> 
<dd>Failure absolute difference threshold (default: 1e-06)</dd> 
<dt><b><b>-failrelative</b> VAL</b></dt> 
<dd>Failure relative threshold (default: 0)</dd> 
<dt><b><b>-failpercent</b> PERCENT</b></dt> 
<dd>Allow this percentage of failures (default: 0)</dd> 
<dt><b><b>-hardfail</b> VAL</b></dt> 
<dd>Fail if any one pixel exceeds this error (default: inf)</dd> 
<dt><b><b>-allowfailures</b> N</b></dt> 
<dd>OK for this number of pixels to fail by any amount (default: 0)</dd> 
<dt><b><b>-warn</b> VAL</b></dt> 
<dd>Warning absolute difference threshold (default: 1e-06)</dd> 
<dt><b><b>-warnrelative</b> VAL</b></dt> 
<dd>Warning relative threshold (default: 0)</dd> 
<dt><b><b>-warnpercent</b> PERCENT</b></dt> 
<dd>Allow this percentage of warnings (default: 0)</dd> 
<dt><b><b>-hardwarn</b> VAL</b></dt> 
<dd>Warn if any one pixel exceeds this error (default: inf)</dd> 
<dt><b><b>-p</b></b></dt> 
<dd>Perform perceptual (rather than numeric) comparison</dd>
</dl> <p>Difference image <i>options</i></p> <dl> 
<dt><b><b>-o</b> FILENAME</b></dt> 
<dd>Output difference image</dd> 
<dt><b><b>-od</b></b></dt> 
<dd>Output image only if nonzero difference</dd> 
<dt><b><b>-abs</b></b></dt> 
<dd>Output image of absolute value, not signed difference</dd> 
<dt><b><b>-scale</b> FACTOR</b></dt> 
<dd>Scale the output image by this factor (default: 1)</dd>
</dl>
