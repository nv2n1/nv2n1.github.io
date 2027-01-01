---
title: "mdraw_text_per_char_extents(3)"
name: "mdraw_text_per_char_extents"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_text_per_char_extents/"
description: "mdraw_text_per_char_extents –"
---

<p>mdraw_text_per_char_extents –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_text_per_char_extents (MFrame * frame, MText * mt, int from, int to, MDrawControl * control, MDrawMetric * ink_array_return, MDrawMetric * logical_array_return, int array_size, int * num_chars_return, MDrawMetric * overall_ink_return, MDrawMetric * overall_logical_return)</code></pre><h2>DESCRIPTION</h2>
<p>Compute the text dimensions of each character of M-text. The <b>mdraw_text_per_char_extents()</b> function computes the drawn metric of each character between <b>from</b> and <b>to</b> of M-text <b>mt</b> assuming that they are drawn on a window of frame <b>frame</b> using the <b>mdraw_text_with_control()</b> function with the drawing control object <b>control</b>.</p>
<p><b>array_size</b> specifies the size of <b>ink_array_return</b> and <b>logical_array_return</b>. Each successive element of <b>ink_array_return</b> and <b>logical_array_return</b> are set to the drawn ink and logical metrics of successive characters respectively, relative to the drawing origin of the M-text. The number of elements of <b>ink_array_return</b> and <b>logical_array_return</b> that have been set is returned to <b>num_chars_return</b>.</p>
<p>If <b>array_size</b> is too small to return all metrics, the function returns -1 and store the requested size in <b>num_chars_return</b>. Otherwise, it returns zero.</p>
<p>If pointer <b>overall_ink_return</b> and <b>overall_logical_return</b> are not NULL, this function also computes the metrics of the overall text and stores the results in the members of the structure pointed to by <b>overall_ink_return</b> and <b>overall_logical_return</b>.</p>
<p>If <b>control-&gt;two_dimensional</b> is nonzero, this function computes only the metrics of characters in the first line.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
