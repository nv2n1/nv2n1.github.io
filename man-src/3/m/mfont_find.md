---
title: "mfont_find(3)"
name: "mfont_find"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_find/"
description: "mfont_find –"
---

<p>mfont_find –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MFont* mfont_find (MFrame * frame, MFont * spec, int * score, int max_size)</code></pre><h2>DESCRIPTION</h2>
<p>Find a font. The <b>mfont_find()</b> function returns a pointer to the available font that matches best the specification <b>spec</b> on frame <b>frame</b>.</p>
<p><b>score</b>, if not NULL, must point to a place to store the score value that indicates how well the found font matches to <b>spec</b>. The smaller score means a better match.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
