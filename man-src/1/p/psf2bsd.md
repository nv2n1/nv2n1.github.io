---
title: "psf2bsd(1)"
name: "psf2bsd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf2bsd/"
description: "psf2bsd – convert a PC Screen Font file to a BSD soft-font kernel header"
---

<p>psf2bsd – convert a PC Screen Font file to a BSD soft-font kernel header</p> <h2>SYNOPSIS</h2>
<pre><code>psf2bsd [--name=NAME] [--typeface=NAME] [--encoding=ENC] [--first=FIRST] [--last=LAST] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>psf2bsd converts a font in the .PSF format to the format used by the NetBSD 'wsfont' kernel headers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=NAME</b></dt> 
<dd>Sets the name of the C structure that will contain the font. This defaults to 'font'. For example, --name=bold8x16</dd> 
<dt><b>--typeface=NAME</b></dt> 
<dd>Sets the displayed name of the typeface. For example, --name=Boldface</dd> 
<dt><b>--encoding=ENC</b></dt> 
<dd>Sets the encoding to use. This should be one of the WSDISPLAY_FONTENC_* macros. For convenience, you can also use --encoding=437 as shorthand for WSDISPLAY_FONTENC_IBM and --encoding=819 for WSDISPLAY_FONTENC_ISO.</dd> 
<dt><b>--first=FIRST</b></dt> 
<dd>Sets the first character to include in the output file.</dd> 
<dt><b>--last=LAST</b></dt> 
<dd>Sets the last character to include in the output file.   </dd>
</dl> <h2>BUGS</h2>
<p>For anything other than the simplest test cases, horizontal alignment of the output will almost certainly look untidy.</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
