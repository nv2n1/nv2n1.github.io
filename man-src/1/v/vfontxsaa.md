---
title: "vfontxsaa(1)"
name: "vfontxsaa"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfontxsaa/"
description: "vfontxsaa – Double character height and width in a Berkeley vfont file"
---

<p>vfontxsaa – Double character height and width in a Berkeley vfont file</p> <h2>SYNOPSIS</h2>
<pre><code>vfontxsaa [--v1] [--v2] [--big-endian] [--little-endian] [INPUTFILE [OUTPUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>vfontxsaa doubles the height and width of all characters in a font in the Berkeley vfont format, using the SAA5050 algorithm to smooth diagonal lines.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--v1</b></dt> 
<dd>Output in the original vfont(5) format. This is subject to the limitations of the format: At most 256 characters, at most 127x127 pixels per character, and no Unicode directory</dd> 
<dt><b>--v2</b></dt> 
<dd>Output in vfont2(5) format. This allows more characters, larger bitmaps, and Unicode, but is currently supported by psftools utilities.</dd> 
<dt><b>--big-endian</b></dt> 
<dd>When writing in the original vfont format, create a big-endian file (suitable for platforms such as SunOS).</dd> 
<dt><b>--little-endian</b></dt> 
<dd>When writing in the original vfont format, create a little-endian file (default behaviour)</dd>
</dl> <h2>SEE ALSO</h2>
<p>psfxsaa(1), vfont(5)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
