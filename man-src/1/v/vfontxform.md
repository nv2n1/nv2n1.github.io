---
title: "vfontxform(1)"
name: "vfontxform"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfontxform/"
description: "vfontxform – Apply various transformations to a BSD vfont file"
---

<p>vfontxform – Apply various transformations to a BSD vfont file</p> <h2>SYNOPSIS</h2>
<pre><code>vfontxform [--first=FIRST] [--last=LAST] [--256] [--bold=RANGE] [--double=RANGE] [--flip=RANGE] [--repeat=RANGE] [--thin=RANGE] [--strip] [--codepage=CODEPAGE] [--setcodepage=CODEPAGE] [--permute=FILE] [--v1] [--v2] [--big-endian] [--little-endian] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>vfontxform extracts some or all characters from a font in the BSD vfont format, applies various transformations, and saves the result as another vfont font. Subsets can be extracted as a range of characters, as a codepage, or both.</p>
<p>The character ranges passed to --bold, --double and so on are optional. If present, they are formed as a comma-separated list - each element is nnn for a single character, nnn-nnn for a contiguous set of characters. For example, to apply --repeat to characters 8,10 and 179 to 223: <b>--repeat=8,10,179-223</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--codepage=x</b></dt> 
<dd>Extracts only the characters in the given codepage (requires the source PSF file to have a Unicode directory). Any characters in the codepage not present in the source font are replaced by blanks. The codepage can be specified by number or name; see psfpages(1) for a list of acceptable codepage names.</dd> 
<dt><b>--setcodepage=x</b></dt> 
<dd>Replace any Unicode information in the extracted font by the Unicode mappings for the specified codepage. Note that this option does not change the character bitmaps in any way.</dd> 
<dt><b>--strip</b></dt> 
<dd>Forces the output font to be written with no Unicode directory, even if the source font had one.</dd> 
<dt><b>--first=n</b></dt> 
<dd>Extracts characters starting at the specified character.</dd> 
<dt><b>--last=n</b></dt> 
<dd>Extracts characters up to and including the specified character.</dd> 
<dt><b>--256</b></dt> 
<dd>Equivalent to --first=0 --last=255.</dd> 
<dt><b>--permute=filename</b></dt> 
<dd>Rearrange the character bitmaps in the output file. This only affects character bitmaps, not the Unicode directory. The filename passed to --permute can be &quot;-&quot; for standard input; its format should be a series of lines, each containing two numbers separated by a comma. The first number is the character number to change from, and the second is the number to change to. For example, two lines, the first reading &quot;65,66&quot; and the second reading &quot;66,65&quot;, will swap the glyphs for A and B. Anything after a # or ; is a comment. The numbers used relate to the source file, before any subset is extracted.</dd> 
<dt><b>--bold=RANGE</b></dt> 
<dd>Makes characters bold by drawing them twice. Note that if no --width option is supplied, this will make the target font one pixel wider than the source font.</dd> 
<dt><b>--double=RANGE</b></dt> 
<dd>Doubles each row in the source character.</dd> 
<dt><b>--flip=RANGE</b></dt> 
<dd>Mirror characters left/right.</dd> 
<dt><b>--thin=RANGE</b></dt> 
<dd>Makes characters thin by reducing vertical lines wider than one pixel.</dd> 
<dt><b>--v1</b></dt> 
<dd>Output in the original vfont(5) format. This is subject to the limitations of the format: At most 256 characters, at most 127x127 pixels per character, and no Unicode directory.</dd> 
<dt><b>--v2</b></dt> 
<dd>Output in vfont2(5) format. This allows more characters, larger bitmaps, and Unicode, but is currently supported only by psftools utilities.</dd> 
<dt><b>--big-endian</b></dt> 
<dd>When writing in the original vfont format, create a big-endian file (suitable for platforms such as SunOS).</dd> 
<dt><b>--little-endian</b></dt> 
<dd>When writing in the original vfont format, create a little-endian file.</dd>
</dl>
<p>If a codepage and --first / --last are both specified, the --first / --last apply to the subset of characters extracted by the codepage. Similarly all character ranges on --bold, --thin etc. apply to the extracted subset.</p>
 <h2>SEE ALSO</h2>
<p>psfpages(1),psfxform(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
