---
title: "mdraw_text_extents(3)"
name: "mdraw_text_extents"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_text_extents/"
description: "mdraw_text_extents –"
---

<p>mdraw_text_extents –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_text_extents (MFrame * frame, MText * mt, int from, int to, MDrawControl * control, MDrawMetric * overall_ink_return, MDrawMetric * overall_logical_return, MDrawMetric * overall_line_return)</code></pre><h2>DESCRIPTION</h2>
<p>Compute text pixel width. The <b>mdraw_text_extents()</b> function computes the width of text between <b>from</b> and <b>to</b> of M-text <b>mt</b> when it is drawn on a window of frame <b>frame</b> using the <b>mdraw_text_with_control()</b> function with the drawing control object <b>control</b>.</p>
<p>If <b>overall_ink_return</b> is not NULL, this function also computes the bounding box of character ink of the M-text, and stores the results in the members of the structure pointed to by <b>overall_ink_return</b>. If the M-text has a face specifying a surrounding box, the box is included in the bounding box.</p>
<p>If <b>overall_logical_return</b> is not NULL, this function also computes the bounding box that provides minimum spacing to other graphical features (such as surrounding box) for the M-text, and stores the results in the members of the structure pointed to by <b>overall_logical_return</b>.</p>
<p>If <b>overall_line_return</b> is not NULL, this function also computes the bounding box that provides minimum spacing to the other M-text drawn, and stores the results in the members of the structure pointed to by <b>overall_line_return</b>. This is a union of <b>overall_ink_return</b> and <b>overall_logical_return</b> if the members min_line_ascent, min_line_descent, max_line_ascent, and max_line_descent of <b>control</b> are all zero.</p> <h2>RETURN VALUE</h2>
<p>This function returns the width of the text to be drawn in the unit of pixels. If <b>control-&gt;two_dimensional</b> is nonzero and the text is drawn in multiple physical lines, it returns the width of the widest line. If an error occurs, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
