---
title: "ufond(1)"
name: "ufond"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ufond/"
description: "ufond – convert UNIX font files into Macintosh format"
---

<p>ufond – convert UNIX font files into Macintosh format</p> <h2>SYNOPSIS</h2>
<pre><code>ufond [-dfont] [-macbin] [-res] [-script name] fontfile...</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>ufond</b> takes UNIX font files, wraps them in a Macintosh resource fork, creates a family for them, and then wraps that in a macbinary or binhex file.</p>
<p>The program reads one or more font files, specified at the end of the command line, using any of the following formats:</p>
<dl> 
<dt>Glyph Bitmap Distribution (.bdf)</dt> 
 
<dt>TrueType (.ttf)</dt> 
 
<dt>OpenType (.otf)</dt> 
 
<dt>POSTSCRIPT Binary format (.pfb)</dt> 

</dl>
<p>All fonts with the same font family name will be placed in the same FOND. The program associates the name of a POSTSCRIPT font with a bitmap font, as well as handling bold, italic, and other variants properly.</p>
<p>The generated Macintosh files will be in one of three formats:</p>
<dl> 
<dt>MacBinary (default)</dt> 
 
<dt>dfont (data fork resource file format, used by MacOS X)</dt> 
 
<dt>bare resource fork (you have to know how to transform this into a real resource fork)</dt> 

</dl>
<p>The program normally assumes that your fonts are in the roman script system. If this is not true you may specify a script directly. The program knows the names of a few scripts (greek, cyrillic, hebrew, arabic) which may be entered directly; otherwise you must know the Macintosh script number.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dfont</b></dt> 
<dd>Generate Macintosh files in dfont format.</dd> 
<dt><b>-macbin</b></dt> 
<dd>Generate Macintosh files in MacBinary format.</dd> 
<dt><b>-res</b></dt> 
<dd>Generate Macintosh files in resource format.</dd> 
<dt><b>-script</b><i> name</i></dt> 
<dd>Specify the Macintosh script number.</dd>
</dl> <h2>AUTHOR</h2>
<p>George Williams (gww@silcom.com).</p>
<p>Manual page by Ziying Sherwin (sherwin@nlm.nih.gov) and R.P.C Rodgers (rodgers@nlm.nih.gov), Lister Hill National Center for Biomedical Communications, U.S. National Library of Medicine.</p>
