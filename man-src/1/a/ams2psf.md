---
title: "ams2psf(1)"
name: "ams2psf"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ams2psf/"
description: "ams2psf – convert an Amstrad CP/M font to a PC Screen Font file."
---

<p>ams2psf – convert an Amstrad CP/M font to a PC Screen Font file.</p> <h2>SYNOPSIS</h2>
<pre><code>ams2psf [--codepage=CODEPAGE] [--psf1] [--psf2] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>ams2psf converts a file, presumed to contain an Amstrad CP/M font, to the .PSF format.</p>
<p>The following file formats are auto-detected: LocoScript screen fonts (SCRCHAR.JOY); COM files created by psf2ams(1) or the PCW utilities SETFONT and LETAFONT; raw fonts of size 2048 or 4096 bytes. If none of these applies, ams2psf will search for the first 8 bytes of the standard PCW font within the input file; this will locate a font, provided that character zero has not been redefined. This allows the font to be extracted from a CP/M (or LocoScript 1) system file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--codepage=CODEPAGE</b></dt> 
<dd>Add a Unicode directory for the specified codepage, which can be identified by number or name. See psfpages(1) for a list of valid codepage names.</dd> 
<dt><b>--psf1</b></dt> 
<dd>Force output in the PSF1 format.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Force output in the PSF2 format (default).  </dd>
</dl> <h2>BUGS</h2>
<p>The font search algorithm will produce odd results on EMS files used by LocoScript 2 and higher, since they store characters in a different order from CP/M and LocoScript 1.</p> <h2>SEE ALSO</h2>
<p>psf2ams(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
