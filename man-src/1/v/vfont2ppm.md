---
title: "vfont2ppm(1)"
name: "vfont2ppm"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfont2ppm/"
description: "vfont2ppm – convert a vfont or vfont2 file to a portable bitmap"
---

<p>vfont2ppm – convert a vfont or vfont2 file to a portable bitmap</p> <h2>SYNOPSIS</h2>
<pre><code>vfont2ppm [-across=columns] [-align] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>vfont2ppm converts a font in the .PSF format to a Portable PixMap image showing all its characters, 32 (by default) to a line. This allows vfont files to be previewed easily - just pipe them to &quot;vfont2ppm | xv -&quot;.</p>
<p>In the resulting image, the character's baseline point will be shown in red, with the horizontal and vertical baselines in green. If the baseline point is outside the character bitmap, the space between it and the bitmap will be shown in yellow.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--across=columns</b></dt> 
<dd>Set the number of columns to display (32 by default). The count of rows will be derived from the count of columns. <b>--align</b> By default, the character bitmaps are shown with no attempt to align them horizontally or vertically - so a character with a descender, like &quot;p&quot;, may appear at different height from one without, like &quot;o&quot;. If the <i>--align</i> option is present, their horizontal and vertical basepoints will be aligned to a grid. This may result in more white space between the bitmaps.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xv/">xv</a>(1), psf2xbm(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
