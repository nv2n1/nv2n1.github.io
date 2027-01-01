---
title: "Font::TTF::Woff(3)"
name: "font-ttf-woff"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-woff/"
description: "Font::TTF::WOFF – holds Web Open Font File (WOFF) data for the font"
---

<p>Font::TTF::WOFF – holds Web Open Font File (WOFF) data for the font</p> <h2>DESCRIPTION</h2>
<p>This contains the WOFF packaging data.</p> <h2>INSTANCE VARIABLES</h2>
<p>This object supports the following instance variables (which, because they reflect the structure of the table, do not begin with a space):</p>
<dl> 
<dt>majorVersion</dt> 
 
<dt>minorVersion</dt> 
<dd>The two version integers come directly from the WOFF font header.</dd> 
<dt>metaData</dt> 
<dd>Contains a reference to Font::TTF::Woff::Meta structure, if the font has WOFF metadata.</dd> 
<dt>privateData</dt> 
<dd>Contains a reference to a Font::TTF::Woff::Private structure, if the font has a WOFF private data block</dd>
</dl>  <h2>AUTHOR</h2>
<p>Bob Hallissy. &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
