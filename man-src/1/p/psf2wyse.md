---
title: "psf2wyse(1)"
name: "psf2wyse"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2wyse/"
description: "psf2wyse – convert a PC Screen Font file to a Wyse-60 soft font"
---

<p>psf2wyse – convert a PC Screen Font file to a Wyse-60 soft font</p> <h2>SYNOPSIS</h2>
<pre><code>psf2wyse [--bank=BANK] [--dest=DEST] [--height=HEIGHT] [--first=FIRST] [--last=LAST] [--nulls=COUNT] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2wyse converts a font in the .PSF format to a soft-font suitable for use with Wyse-60 and compatible terminals. The resulting soft-font can be saved as a text file, or just sent straight to the terminal.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--bank=BANK</b></dt> 
<dd>The Wyse-60 has four banks of 128 characters each, numbered 0 to 3. By default the first two contain the 16-pixel font used in 25-line modes, and the second two contain the 9-pixel font used in 43-line modes. This option sets the first bank to load into; note that psf2wyse will load into subsequent banks if there are more characters in the font than will fit into one.</dd> 
<dt><b>--dest=DEST</b></dt> 
<dd>Specifies the first character to populate in the destination bank. By default this is zero.</dd> 
<dt><b>--first=FIRST</b></dt> 
<dd>Starts generating the font at character FIRST.</dd> 
<dt><b>--last=LAST</b></dt> 
<dd>Finishes generating the font after doing character LAST.</dd> 
<dt><b>--height=HEIGHT</b></dt> 
<dd>Sets the height of the characters which will be sent to the terminal. By default this is 16, whatever the height of the font being converted; on a Wyse-60, attempts to define characters at other heights appear to be ignored.</dd> 
<dt><b>--nulls=COUNT</b></dt> 
<dd>After sending the definition for a character, send COUNT null bytes. This appears to be necessary to make sure the terminal doesn't miss the start of a character while it's still processing the previous character. By default COUNT is 8.  </dd>
</dl> <h2>BUGS</h2>
<p>The terminal screen tends to flicker like crazy while characters not in the current bank are being defined.</p> <h2>SEE ALSO</h2>
<p>pat2sf(1), sf2pat(1), wyse2psf(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
