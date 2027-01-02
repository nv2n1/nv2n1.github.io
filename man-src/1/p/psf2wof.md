---
title: "psf2wof(1)"
name: "psf2wof"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2wof/"
description: "psf2wof – convert part or all of a PSF font to Hercules WriteOn format"
---

<p>psf2wof – convert part or all of a PSF font to Hercules WriteOn format</p> <h2>SYNOPSIS</h2>
<pre><code>psf2wof [--first=FIRST] [--last=LAST] [--256] [--codepage=CODEPAGE] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2wof saves some or all characters from a .PSF font as a .wof font which should be suitable for the Hercules WriteOn word processor.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--codepage=x</b></dt> 
<dd>Extracts only the characters in the given codepage (requires the source PSF file to have a Unicode directory). Any characters in the codepage not present in the source font are replaced by blanks. The codepage can be specified by number or name; see psfpages(1) for a list of acceptable codepage names.</dd> 
<dt><b>--first=n</b></dt> 
<dd>Extracts characters starting at the specified character.</dd> 
<dt><b>--last=n</b></dt> 
<dd>Extracts characters up to and including the specified character.</dd> 
<dt><b>--256</b></dt> 
<dd>Equivalent to --first=0 --last=255.</dd>
</dl>
<p>If a codepage and a range of characters are both specified, the range is applied to the subset of characters extracted by the codepage.</p> <h2>SEE ALSO</h2>
<p>wof2psf(1), psfpages(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
