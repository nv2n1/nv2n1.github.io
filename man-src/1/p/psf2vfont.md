---
title: "psf2vfont(1)"
name: "psf2vfont"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2vfont/"
description: "psf2vfont – convert a PC Screen Font file to a BSD vfont"
---

<p>psf2vfont – convert a PC Screen Font file to a BSD vfont</p> <h2>SYNOPSIS</h2>
<pre><code>psf2vfont [--v1] [--v2] [--big-endian] [--basepoint=x,y] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2vfont converts a font in the .PSF format to the BSD vfont(5) format.</p> <h2>OPTIONS</h2>
<p><b>--v1</b> Output in the original vfont(5) format. This is subject to the limitations of the format: At most 256 characters, at most 127x127 pixels per character, and no Unicode directory.</p>
<dl> 
<dt><b>--v2</b></dt> 
<dd>Output in vfont2(5) format. This allows more characters, larger bitmaps, and Unicode, but is currently supported only by psftools utilities.</dd> 
<dt><b>--big-endian</b></dt> 
<dd>When writing in the original vfont format, create a big-endian file (suitable for platforms such as SunOS).</dd> 
<dt><b>--basepoint=x,y</b></dt> 
<dd>In a vfont each character has a basepoint, and when characters are printed the basepoints are used to align them. By default this will be calculated as the bottom left-hand corner of character 65 (capital A). This option allows it to be set manually.</dd>
</dl> <h2>SEE ALSO</h2>
<p>vfont2psf(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
