---
title: "m17nFontset(3)"
name: "m17nfontset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nfontset/"
description: "m17nFontset_-_Fon – – A fontset is an object that maps a character to fonts."
---

<p>m17nFontset_-_Fon – - A fontset is an object that maps a character to fonts.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>MFontset * mfontset (char *name) Return a fontset. MSymbol mfontset_name (MFontset *fontset) Return the name of a fontset. MFontset * mfontset_copy (MFontset *fontset, char *name) Make a copy of a fontset. int mfontset_modify_entry (MFontset *fontset, MSymbol script, MSymbol language, MSymbol charset, MFont *spec, MSymbol layouter_name, int how) Modify the contents of a fontset. MPlist * mfontset_lookup (MFontset *fontset, MSymbol script, MSymbol language, MSymbol charset) Lookup a fontset.</p><h2>Detailed Description</h2>
<p>A fontset is an object that maps a character to fonts.</p>

<p>A <i>fontset</i> is an object of the type MFontset<i>. When drawing an M-text, a fontset provides rules to select a font for each character in the M-text according to the following information.</i></p>

<ul> <li>The script character property of a character.</li> <li>The language text property of a character.</li> <li>The charset text property of a character.</li>
</ul>
<p>The documentation of <b>mdraw_text()</b> describes how that information is used.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
