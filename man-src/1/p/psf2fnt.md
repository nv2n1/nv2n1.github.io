---
title: "psf2fnt(1)"
name: "psf2fnt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2fnt/"
description: "psf2fnt – Convert a PC Screen Font file to a Windows font-resource file"
---

<p>psf2fnt – Convert a PC Screen Font file to a Windows font-resource file</p> <h2>SYNOPSIS</h2>
<pre><code>psf2fnt [--ascent=ASC] [--bold] [--brkchar=CHAR] [--copy=COPYRIGHT] [--codepage=CODEPAGE] [--charset=CHARSET] [--defchar=DEFAULT] [--firstchar=FIRST] [--fontname=NAME] [--horzres=DPI] [--italic] [--lastchar=CHAR] [--pointsize=SIZE] [--version=FORMAT] [--vertres=DPI] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2fnt saves some or all characters from a .PSF font as a Windows font-resource file, as used by the Windows SDK tool FONTEDIT. The resulting file can then be processed with fnts2fon(1) to create an installable font.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ascent</b></dt> 
<dd>Sets the distance from the baseline to the top of the character. This defaults to the height of the font, minus 1.</dd> 
<dt><b>--bold</b></dt> 
<dd>Marks the resulting font as bold.</dd> 
<dt><b>--brkchar=nnn</b></dt> 
<dd>Sets the index of the character used to print word breaks. Defaults to 32 (space).</dd> 
<dt><b>--charset=charset</b></dt> 
<dd>Sets the character set of the resulting font. This can be one of the words ANSI, OEM or SYMBOL; or a numeric value.</dd> 
<dt><b>--codepage=x</b></dt> 
<dd>Extracts only the characters in the given codepage (requires the source PSF file to have a Unicode directory). Any characters in the codepage not present in the source font are replaced by blanks. The codepage can be specified by number or name; see psfpages(1) for a list of acceptable codepage names.</dd> 
<dt><b>--copy=string</b></dt> 
<dd>Sets the copyright string in the resulting font. Note that spaces will have to be escaped to hide them from the shell.</dd> 
<dt><b>--defchar=nnn</b></dt> 
<dd>Sets the index of the character used to display out-of-range characters. Defaults to 46 (full stop).</dd> 
<dt><b>--first=n</b></dt> 
<dd>Extracts characters starting at the specified character.</dd> 
<dt><b>--fontname=name</b></dt> 
<dd>Sets the name of the output font.</dd> 
<dt><b>--horzres=nnn</b></dt> 
<dd>Sets the horizontal resolution of the font in DPI. Defaults to 48.</dd> 
<dt><b>--italic</b></dt> 
<dd>Marks the font as italic.</dd> 
<dt><b>--last=n</b></dt> 
<dd>Extracts characters up to and including the specified character.</dd> 
<dt><b>--pointsize=n</b></dt> 
<dd>Sets the font point size. This defaults to the font height in pixels.</dd> 
<dt><b>--version=n</b></dt> 
<dd>Sets the file format version. This can be 1, 2 or 3. Version 1.1.3uld only be used if you are creating a font for Windows 1.0. Version 1.1.3uld be used if the font is less than 64k in size; otherwise, use Version 3.</dd>
</dl>
<p>If a codepage and a range of characters are both specified, the range is applied to the subset of characters extracted by the codepage.</p> <h2>SEE ALSO</h2>
<p>fnt2psf(1), psfpages(1), vfont2fnt(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
