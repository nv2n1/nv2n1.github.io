---
title: "fnt2vfont(1)"
name: "fnt2vfont"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fnt2vfont/"
description: "fnt2vfont – Convert a Windows font-resource file to BSD vfont format"
---

<p>fnt2vfont – Convert a Windows font-resource file to BSD vfont format</p> <h2>SYNOPSIS</h2>
<pre><code>fnt2vfont [--codepage=page] [--v1] [--v2] [--big-endian] [--basepoint=x] [--codepage=x] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>fnt2vfont converts a Windows font-resource file (.FNT) to BSD vfont format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--v1</b></dt> 
<dd>Output in the original vfont(5) format. This is subject to the limitations of the format: At most 256 characters, at most 127x127 pixels per character, and no Unicode directory.</dd> 
<dt><b>--v2</b></dt> 
<dd>Output in vfont2(5) format. This allows more characters, larger bitmaps, and Unicode, but is currently supported only by psftools utilities.</dd> 
<dt><b>--big-endian</b></dt> 
<dd>When writing in the original vfont format, create a big-endian file (suitable for platforms such as SunOS).</dd> 
<dt><b>--basepoint=x</b></dt> 
<dd>In a vfont each character has a basepoint, and when characters are printed the basepoints are used to align them. The vertical position of the basepoint is determined from the FNT file. By default the horizontal position is the bottom left-hand corner of character 65 (capital A), but this option allows it to be set manually.</dd> 
<dt><b>--codepage=page</b></dt> 
<dd>Add a Unicode directory for the specified codepage, which can be identified by number or name. See psfpages(1) for a list of valid codepage names. If this option is not supplied, the program will assume codepage 437 for fonts in the &quot;OEM&quot; character set, and 1252 for fonts in the &quot;ANSI&quot; character set.</dd>
</dl> <h2>SEE ALSO</h2>
<p>vfont2fnt(1), psf2raw(1), mda2psf(1), psfpages(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
