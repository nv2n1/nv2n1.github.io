---
title: "pngcomp(1)"
name: "pngcomp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pngcomp/"
description: "pngcomp – PNG (Portable Network Graphics) comparison tool"
---

<p>pngcomp – PNG (Portable Network Graphics) comparison tool</p> <h2>SYNOPSIS</h2>
<pre><code>pngcomp [-vVh] image1.png image2.png</code></pre><h2>DESCRIPTION</h2>
<p><b>pngcomp</b> gives some basic statistics about the difference between two images. It was created as a measure of various color quantization methods.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose, does nothing as yet.</dd> 
<dt><b>-V</b></dt> 
<dd>Version, prints version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Help, prints this message.</dd>
</dl> <h2>NOTES</h2>
<p>The stats created by this program are purely based on the Euclidean distance in RGBA space between the pixels of the images. Later versions will include different measures such as CIE color space measurements and filters for perception models.</p>
<p>The error calculation used reflects the perceived quality of images only roughly.</p>
<p>To determine what image is better nothing can surpass having a look for yourself!</p> <h2>AUTHOR</h2>
<p>pngcomp was written by Stuart Coyle &lt;stuart@cybertherial.com&gt;.</p>
<p>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;, for the Debian project (but may be used by others).</p>
