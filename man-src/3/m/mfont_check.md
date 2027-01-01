---
title: "mfont_check(3)"
name: "mfont_check"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_check/"
description: "mfont_check –"
---

<p>mfont_check –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mfont_check (MFrame * frame, MFontset * fontset, MSymbol script, MSymbol language, MFont * font)</code></pre><h2>DESCRIPTION</h2>
<p>Check the usability of a font. The <b>mfont_check()</b> function checkes if <b>font</b> can be used for <b>script</b> and <b>language</b> in <b>fontset</b> on <b>frame</b>.</p> <h2>RETURN VALUE</h2>
<p>If the font is usable, return 1. Otherwise return 0.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
