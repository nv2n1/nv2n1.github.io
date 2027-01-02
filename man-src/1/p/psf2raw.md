---
title: "psf2raw(1)"
name: "psf2raw"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2raw/"
description: "psf2raw – convert part or all of a PC Screen Font file to a raw font"
---

<p>psf2raw – convert part or all of a PC Screen Font file to a raw font</p> <h2>SYNOPSIS</h2>
<pre><code>psf2raw [--first=FIRST] [--last=LAST] [--256] [--flip] [--codepage=CODEPAGE] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2raw saves some or all characters from a .PSF font as a raw file (plain font data); this format is frequently used by console font editors under DOS and other platforms.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--codepage=x</b></dt> 
<dd>Extracts only the characters in the given codepage (requires the source PSF file to have a Unicode directory). Any characters in the codepage not present in the source font are replaced by blanks. The codepage can be specified by number or name; see psfpages(1) for a list of acceptable codepage names.</dd> 
<dt><b>--first=n</b></dt> 
<dd>Extracts characters starting at the specified character.</dd> 
<dt><b>--last=n</b></dt> 
<dd>Extracts characters up to and including the specified character.</dd> 
<dt><b>--256</b></dt> 
<dd>Equivalent to --first=0 --last=255.</dd> 
<dt><b>--flip</b></dt> 
<dd>Reverses the order if bits in each byte. Used to export to systems such as the Apricot Xi where the mapping of bits to pixels is the reverse of the convention on PC hardware.</dd>
</dl>
<p>If a codepage and a range of characters are both specified, the range is applied to the subset of characters extracted by the codepage.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-raw2psf/">raw2psf</a>(1), psfpages(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
