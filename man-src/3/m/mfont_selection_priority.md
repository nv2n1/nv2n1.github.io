---
title: "mfont_selection_priority(3)"
name: "mfont_selection_priority"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_selection_priority/"
description: "mfont_selection_priority –"
---

<p>mfont_selection_priority –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol* mfont_selection_priority ()</code></pre><h2>DESCRIPTION</h2>
<p>Return the font selection priority. The <b>mfont_selection_priority()</b> function returns a newly created array of six symbols. The elements are the following keys of font properties ordered by priority.</p>
<p>Mfamily, Mweight, Mstyle, Mstretch, Madstyle, Msize.</p>
<p>The m17n library selects the best matching font according to the order of this array. A font that has a different value for a property of lower priority is preferred to a font that has a different value for a property of higher priority.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
