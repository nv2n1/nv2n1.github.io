---
title: "exrmakepreview(1)"
name: "exrmakepreview"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exrmakepreview/"
description: "exrmakepreview – for creating preview images for OpenEXR files."
---

<p>exrmakepreview – for creating preview images for OpenEXR files.</p> <h2>SYNOPSIS</h2>
<pre><code>exrmakepreview [options] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>exrmakepreview</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>exrmakepreview</b> reads an OpenEXR image from infile, generates a preview image, adds it to the image's header, and saves the result in outfile. Note that the infile and outfile must not refer to the same file (i.e. the program cannot edit an image file &quot;in place&quot;).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-w x</b></dt> 
<dd>sets the width of the preview image to x pixels (default is 100)</dd> 
<dt><b>-e s</b></dt> 
<dd>adjusts the preview image's exposure by s f-stops (default is 0). Positive values make the image brighter, negative values make it darker.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-h</b></dt> 
<dd>prints these options  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Andrew Lau &lt;netsnipe@users.sourceforge.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
