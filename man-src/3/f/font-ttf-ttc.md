---
title: "Font::TTF::Ttc(3)"
name: "font-ttf-ttc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-ttc/"
description: "Font::TTF::Ttc – Truetype Collection class"
---

<p>Font::TTF::Ttc – Truetype Collection class</p> <h2>DESCRIPTION</h2>
<p>A TrueType collection is a collection of TrueType fonts in one file in which tables may be shared between different directories. In order to support this, the TTC introduces the concept of a table being shared by different TrueType fonts. This begs the question of what should happen to the ' PARENT' property of a particular table. It is made to point to the first directory object which refers to it. It is therefore up to the application to sort out any confusion. Confusion only occurs if shared tables require access to non-shared tables. This should not happen since the shared tables are dealing with glyph information only and the private tables are dealing with encoding and glyph identification. Thus the general direction is from identification to glyph and not the other way around (at least not without knowledge of the particular context).</p> <h2>INSTANCE VARIABLES</h2>
<p>The following instance variables are preceded by a space</p>
<dl> 
<dt>fname (P)</dt> 
<dd>Filename for this TrueType Collection</dd> 
<dt>INFILE (P)</dt> 
<dd>The filehandle of this collection</dd>
</dl>
<p>The following instance variable does not start with a space</p>
<dl> 
<dt>directs</dt> 
<dd>An array of directories (Font::TTF::Font objects) for each sub-font in the directory</dd>
</dl> <h2>METHODS</h2> <h3>Font::TTF::Ttc-&gt;open($fname)</h3>
<p>Opens and reads the given filename as a TrueType Collection. Reading a collection involves reading each of the directories which go to make up the collection.</p> <h3>$c-&gt;read</h3>
<p>Reads a Collection by reading all the directories in the collection</p> <h3>$c-&gt;find($direct, $name, $check, $off, $len)</h3>
<p>Hunts around to see if a table with the given characteristics of name, checksum, offset and length has been associated with a directory earlier in the list. Actually on checks the offset since no two tables can share the same offset in a TrueType font, collection or otherwise.</p> <h3>$c-&gt;DESTROY</h3>
<p>Closees any opened files by us</p> <h2>BUGS</h2>
<p>No known bugs, but then not ever executed!</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
