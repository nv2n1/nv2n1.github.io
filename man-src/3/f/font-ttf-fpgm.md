---
title: "Font::TTF::Fpgm(3)"
name: "font-ttf-fpgm"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-fpgm/"
description: "Font::TTF::Fpgm – Font program in a TrueType font. Called when a font is loaded"
---

<p>Font::TTF::Fpgm – Font program in a TrueType font. Called when a font is loaded</p> <h2>DESCRIPTION</h2>
<p>This is a minimal class adding nothing beyond a table, but is a repository for fpgm type information for those processes brave enough to address hinting.</p> <h3>$t-&gt;read</h3>
<p>Reading this table is simply a process of reading all the data into the RAM copy. Nothing more is done with it.</p> <h3>$t-&gt;out_xml($context, $depth)</h3>
<p>Outputs Fpgm program as XML</p> <h3>$t-&gt;XML_end($context, $tag, %attrs)</h3>
<p>Parse all that hinting code</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
