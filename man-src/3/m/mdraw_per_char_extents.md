---
title: "mdraw_per_char_extents(3)"
name: "mdraw_per_char_extents"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_per_char_extents/"
description: "mdraw_per_char_extents –"
---

<p>mdraw_per_char_extents –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void mdraw_per_char_extents (MFrame * frame, MText * mt, MDrawMetric * array_return, MDrawMetric * overall_return)</code></pre><h2>DESCRIPTION</h2>
<p>Obtain per character dimension information. The <b>mdraw_per_char_extents()</b> function computes the text dimension of each character in M-text <b>mt</b>. The faces given as text properties in <b>mt</b> and the default face of frame <b>frame</b> determine the fonts to draw the text. Each successive element in <b>array_return</b> is set to the drawn metrics of successive characters, which is relative to the origin of the drawing, and a rectangle for each character in <b>mt</b>. The number of elements of <b>array_return</b> must be equal to or greater than the number of characters in <b>mt</b>.</p>
<p>If pointer <b>overall_return</b> is not NULL, this function also computes the extents of the overall text and stores the results in the members of the structure pointed to by <b>overall_return</b>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
