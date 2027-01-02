---
title: "txt2psf(1)"
name: "txt2psf"
section: "1"
letter: "t"
url: "/docs/linux/man/1-txt2psf/"
description: "txt2psf – compile a PC Screen Font file from a textual description"
---

<p>txt2psf – compile a PC Screen Font file from a textual description</p> <h2>SYNOPSIS</h2>
<pre><code>txt2psf [--psf1] [--psf2] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>txt2psf converts an ASCII source file to a font in the .PSF format.</p> <h2>INPUT FILE FORMAT</h2>
<p>The source file is composed of a header, followed by a series of character definitions. The first line of the header must be &quot;%PSF2&quot;; it is followed by these fields, each on a separate line, in any order:</p>
<dl> 
<dt><b>Version: nnn</b></dt> 
<dd>File format version; currently this must be 0.</dd> 
<dt><b>Flags: nnn</b></dt> 
<dd>This is 1 if the font should include a Unicode table, else 0.</dd> 
<dt><b>Length: nnn</b></dt> 
<dd>The number of characters in this font. If it is too low, the extra characters will be ignored. Too high, and the extras will be left blank.</dd> 
<dt><b>Width: nnn</b></dt> 
<dd>The width of a character cell.</dd> 
<dt><b>Height: nnn</b></dt> 
<dd>The height of a character cell.</dd>
</dl>
<p>After the header, character definitions follow. Each character definition starts as a &quot;%&quot; on a line by itself. It is then followed by two fields, in any order.</p>
<dl> 
<dt><b>Bitmap: bitmapdata</b></dt> 
<dd>The bitmap is composed of width*height cells, each of which is either a '-' (zero) or a '#' (black). Whitespace is ignored. The bitmap can be spread over several lines; the bitmaps created by psf2txt(1) are, for example.</dd> 
<dt><b>Unicode: unicodestring</b></dt> 
<dd>This describes the Unicode characters this bitmap represents. It is formed &quot;[single];[sing]e];...[sequence];[sequence];...&quot; where <i>single</i> is a single hexadecimal number, and <i>sequence</i> is two or more hexadecimal numbers separated by + signs. So &quot;[41];&quot; is an example of a single character, and &quot;[00B4+0065];&quot; is an example of a sequence. If the bitmap doesn't represent any Unicode characters this field may be blank or simply missing.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--psf1</b></dt> 
<dd>Force the resulting file to be in PSF1 format.</dd> 
<dt><b>--psf2</b></dt> 
<dd>Force the resulting file to be in PSF2 format.</dd>
</dl> <h2>BUGS</h2>
<p>The file format is too rigid, and the parser (such as it is) a quick hack.</p>
<p>The &quot;Length:&quot; header should not be necessary; txt2psf should be able to calculate the file size itself.</p> <h2>SEE ALSO</h2>
<p>psf2txt(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
