---
title: "rotate(1)"
name: "rotate"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rotate/"
description: "rotate – Rotate, mirror, and transpose JPEG images (losslessly whenever possible)"
---

<p>rotate – Rotate, mirror, and transpose JPEG images (losslessly whenever possible)</p> <h2>SYNOPSIS</h2>
<pre><code>rotate { options } file [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rotate</b> is a convenience frontend to <b>jpegtran,</b> allowing JPEG images to be rotated, mirrored, or transposed in several ways. These operations are conducted losslessly (i.e., no image recompression) and keep all EXIF metadata intact.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, -flip, --flip {horizontal | vertical}</b></dt> 
<dd>horizontal: Mirror image horizontally (left-right). <br/> vertical : Mirror image vertically (top-bottom).</dd> 
<dt><b>-r, -rotate, --rotate {90 | 180 | 270}</b></dt> 
<dd>90 : Rotate image 90 degrees clockwise. <br/> 180: Rotate image 180 degrees. <br/> 270: Rotate image 270 degrees clockwise (or 90 ccw).</dd> 
<dt><b>-tp, -transpose, --transpose</b></dt> 
<dd>Transpose image (across UL-to-LR axis).</dd> 
<dt><b>-tv, -transverse, --transverse]</b></dt> 
<dd>Transverse transpose (across UR-to-LL axis).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a>(1)</b></p> <h2>AUTHOR</h2>
<p><b>rotate</b> is distributed as a component of <b>jigl</b>, written by Jason Paul &lt;jigl@xome.net&gt;. Its project page is located at <i>http://xome.net/projects/jigl/</i>.</p>
<p>This manual page was adapted from the program help text by Nicholas Breen &lt;nbreen@ofb.net&gt; for the Debian project (but may be used by others).</p>
