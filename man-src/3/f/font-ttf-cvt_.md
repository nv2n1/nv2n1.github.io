---
title: "Font::TTF::Cvt_(3)"
name: "font-ttf-cvt_"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-cvt_/"
description: "Font::TTF::Cvt_ – Control Value Table in a TrueType font"
---

<p>Font::TTF::Cvt_ – Control Value Table in a TrueType font</p> <h2>DESCRIPTION</h2>
<p>This is a minimal class adding nothing beyond a table, but is a repository for cvt type information for those processes brave enough to address hinting.</p> <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>val</dt> 
<dd>This is an array of CVT values. Thus access to the CVT is via:  <pre>    $f-&gt;{'cvt_'}{'val'}[$num];
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the CVT table into both the tables ' dat' variable and the &quot;val&quot; array.</p> <h3>$t-&gt;update</h3>
<p>Updates the RAM file copy ' dat' to be the same as the array.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
