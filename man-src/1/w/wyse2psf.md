---
title: "wyse2psf(1)"
name: "wyse2psf"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wyse2psf/"
description: "wyse2psf – convert a Wyse-60 soft font to a PC Screen Font file."
---

<p>wyse2psf – convert a Wyse-60 soft font to a PC Screen Font file.</p> <h2>SYNOPSIS</h2>
<pre><code>wyse2psf [--height=HEIGHT] [--width=WIDTH] [--codepage=CODEPAGE] [--psf1] [--psf2] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>wyse2psf converts a Wyse-60 soft-font (a sequence of Wyse-60 escape codes) to the .PSF format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--height=HEIGHT</b></dt> 
<dd>Specifies the character height of the resulting PSF. If this is omitted the height of the tallest character in the soft font will be used.</dd> 
<dt><b>--width=WIDTH</b></dt> 
<dd>Specifies the character width of the resulting PSF. If this is omitted 8 will be assumed.</dd> 
<dt><b>--codepage=CODEPAGE</b></dt> 
<dd>Add a Unicode directory for the specified codepage, which can be identified by number or name. See psfpages(1) for a list of valid codepage names.</dd> 
<dt><b>--psf1</b></dt> 
<dd>Force output in the PSF1 format.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Force output in the PSF2 format (default).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>pat2sf(1), sf2pat(1), psf2wyse(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
