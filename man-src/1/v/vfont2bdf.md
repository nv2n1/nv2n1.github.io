---
title: "vfont2bdf(1)"
name: "vfont2bdf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfont2bdf/"
description: "vfont2bdf – convert part or all of a BSD vfont file to an X11 BDF."
---

<p>vfont2bdf – convert part or all of a BSD vfont file to an X11 BDF.</p> <h2>SYNOPSIS</h2>
<pre><code>vfont2bdf [--first=FIRST] [--last=LAST] [--256] [--fontname=NAME] [--defchar=INDEX] [--ascent=VALUE] [--descent=VALUE] [--codepage=CODEPAGE] [--iso10646] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>vfont2bdf saves some or all characters from a .PSF font to an X11-format BDF font file. The resulting file should then be tidied up in an editor such as xmbdfed(1) before being installed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--codepage=x</b></dt> 
<dd>Extracts only the characters in the given codepage (requires the source PSF file to have a Unicode directory). Any characters in the codepage not present in the source font are replaced by blanks. The codepage can be specified by number or name; see psfpages(1) for a list of acceptable codepage names.</dd> 
<dt><b>--first=n</b></dt> 
<dd>Extracts characters starting at the specified character.</dd> 
<dt><b>--last=n</b></dt> 
<dd>Extracts characters up to and including the specified character.</dd> 
<dt><b>--256</b></dt> 
<dd>Equivalent to --first=0 --last=255.</dd> 
<dt><b>--fontname=name</b></dt> 
<dd>Sets the XLFD name of the font being output.</dd> 
<dt><b>--ascent=n</b></dt> 
<dd>Sets the ascent (pixels between the character baseline and the top of the character cell). If this is not entered the value from character 65 ('A') is used.</dd> 
<dt><b>--descent=n</b></dt> 
<dd>Sets the descent (pixels between the character baseline and the bottom of the character cell). If this is not entered the value from character 65 ('A') is used.</dd> 
<dt><b>--defchar=n</b></dt> 
<dd>Sets the number of the default character to use.</dd> 
<dt><b>--iso10646</b></dt> 
<dd>If this option is present and the source file has a Unicode directory, the font will encode the ID of each character as its Unicode position. Otherwise the character's ID is equal to its position in the file.</dd>
</dl>
<p>If a codepage and a range of characters are both specified, the range is applied to the subset of characters extracted by the codepage.</p> <h2>BUGS</h2>
<p>The BDF needs tidying up after generation, as mentioned above.</p> <h2>SEE ALSO</h2>
<p>psf2bdf(1),xmbdfed(1),psfpages(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
