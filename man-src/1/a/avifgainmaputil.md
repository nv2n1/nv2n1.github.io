---
title: "avifgainmaputil(1)"
name: "avifgainmaputil"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avifgainmaputil/"
description: "avifgainmaputil – Tool to manipulate AVIF images with HDR gain maps"
---

<p>avifgainmaputil – Tool to manipulate AVIF images with HDR gain maps</p> <h2>SYNOPSIS</h2>
<pre><code>avifgainmaputil &lt;command&gt; [options] [arguments...]</code></pre><h2>DESCRIPTION</h2> <h3>Available commands:</h3>
<dl> 
<dt>help</dt> 
<dd>Print a command's usage</dd> 
<dt>combine</dt> 
<dd>Create an AVIF image with a gain map from a base image and an alternate image</dd> 
<dt>convert</dt> 
<dd>Convert a JPEG with a gain map to AVIF</dd> 
<dt>tonemap</dt> 
<dd>Tone map an AVIF image that has a gain map to a given HDR headroom (how much brighter the display can go compared to SDR white)</dd> 
<dt>swapbase</dt> 
<dd>Swap the base and alternate images (e.g. if the base image is SDR and the alternate is HDR, makes the base HDR)</dd> 
<dt>extractgainmap</dt> 
<dd>Save the gain map of an AVIF file as an image</dd> 
<dt>printmetadata</dt> 
<dd>Print the metadata of the gain map of an AVIF file</dd>
</dl> <h3>General concepts:</h3>
<dl> 
 
<dd>Gain maps allow creating HDR (High Dynamic Range) images that look good on any display, including SDR (Standard Dynamic Range) displays. Images with gain maps are also backward compatible with viewers that do not support gain maps.</dd> 
 
<dd>An image with a gain map consists of a &quot;base image&quot;, and a &quot;gain map image&quot;. The gain map image contains information used to &quot;tone map&quot; the base image, in order to adapt it to displays with different HDR capabilities. Fully applying the gain map results in a different image called the &quot;alternate image&quot;. The gain map can also be applied partially, giving a result in between the base image and the alternate image.</dd> 
 
<dd>Typically, either the base image or the alternate image is SDR, and the other one is HDR. Both images have a target &quot;HDR headroom&quot; that they are meant to be displayed on. The HDR headroom is the ratio between the maximum brightness of white that the display can produce, and the standard SDR white brightness. This value is usually expressed in log2. An SDR display has an HDR headroom of 0. An HDR display with a headroom of 1 can produce white that is twice as bright as SDR white.</dd> 
 
<dd>Viewers that support gain maps will show the base image, or the alternate image, or something in between, depending on the display's current HDR headroom and the target headroom of the base image and alternate image. Viewers that do not support gain maps will always show the base image.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>avifenc</b>(1), <b>avifdec</b>(1)</p>
