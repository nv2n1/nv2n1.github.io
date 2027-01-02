---
title: "vfont2psf(1)"
name: "vfont2psf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfont2psf/"
description: "vfont2psf – convert a BSD vfont file to a PC Screen Font"
---

<p>vfont2psf – convert a BSD vfont file to a PC Screen Font</p> <h2>SYNOPSIS</h2>
<pre><code>vfont2psf [--psf1] [--psf2] [--align] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>vfont2psf converts a font in the BSD vfont(5) format to the PC Screen Font format.</p>
<p>Since characters in a vfont can be of variable size, and PSF is a fixed-size format, all characters will be increased to the size of the largest character in the file.</p> <h2>OPTIONS</h2>
<p><b>--psf1</b> Output in PSF version 1 format.</p>
<dl> 
<dt><b>--v2</b></dt> 
<dd>Output in PSF version 2 format.</dd> 
<dt><b>--align</b></dt> 
<dd>In a vfont each character has a basepoint, and when characters are printed the basepoints are used to align them. If this option is present, the character bitmaps are moved so that they align correctly; this may further increase the size of bitmaps compared to when the option is not used.</dd>
</dl> <h2>SEE ALSO</h2>
<p>psf2vfont(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
