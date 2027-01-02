---
title: "cpi2psf(1)"
name: "cpi2psf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpi2psf/"
description: "cpi2psf – extract a font from a DOS codepage (.CPI)"
---

<p>cpi2psf – extract a font from a DOS codepage (.CPI)</p> <h2>SYNOPSIS</h2>
<pre><code>cpi2psf [--height=x] [--codepage=nnn] [--psf1] [--psf2] INPUTFILE [OUTPUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>cpi2psf extracts a font from a DOS codepage (.CPI) file. All known codepage file formats are supported (MSDOS, DRDOS, Windows NT, and Linux).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--height=x</b></dt> 
<dd>Extract the font with the specified height. Otherwise the first height found will be used.</dd> 
<dt><b>--codepage=nnn</b></dt> 
<dd>Extract only the specified codepage as a 256-character font. If this option is not present, all the characters of the requested size from all the codepages in the font will be extracted, with duplicates being merged. nnn must be a numeric codepage specifier such as 437 or 850.</dd> 
<dt><b>--psf1</b></dt> 
<dd>Outputs in PSF1 format. It is recommended that this is only used if the --codepage option is also present, otherwise the resulting PSF1 file may not hold all the characters from the codepage.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Outputs in PSF2 format (default).</dd>
</dl> <h2>BUGS</h2>
<p>If no filename is provided, the program will attempt to load its input file from standard input. The success of this operation depends on the internal structure of the CPI file, and the capabilities of the C library.</p> <h2>SEE ALSO</h2>
<p>psfs2cpi(1), cpicomp(1), cpidcomp(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
