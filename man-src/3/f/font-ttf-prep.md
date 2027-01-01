---
title: "Font::TTF::Prep(3)"
name: "font-ttf-prep"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-prep/"
description: "Font::TTF::Prep – Preparation hinting program. Called when ppem changes"
---

<p>Font::TTF::Prep – Preparation hinting program. Called when ppem changes</p> <h2>DESCRIPTION</h2>
<p>This is a minimal class adding nothing beyond a table, but is a repository for prep type information for those processes brave enough to address hinting.</p> <h3>$t-&gt;read</h3>
<p>Reads the data using &quot;read_dat&quot;.</p> <h3>$t-&gt;out_xml($context, $depth)</h3>
<p>Outputs Prep program as XML</p> <h3>$t-&gt;XML_end($context, $tag, %attrs)</h3>
<p>Parse all that hinting code</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
