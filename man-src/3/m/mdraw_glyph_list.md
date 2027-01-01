---
title: "mdraw_glyph_list(3)"
name: "mdraw_glyph_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_glyph_list/"
description: "mdraw_glyph_list –"
---

<p>mdraw_glyph_list –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_glyph_list (MFrame * frame, MText * mt, int from, int to, MDrawControl * control, MDrawGlyph * glyphs, int array_size, int * num_glyphs_return)</code></pre><h2>DESCRIPTION</h2>
<p>Compute information about glyph sequence. The <b>mdraw_glyph_list()</b> function computes information about glyphs corresponding to the text between <b>from</b> and <b>to</b> of M-text <b>mt</b> when it is drawn on a window of frame <b>frame</b> using the <b>mdraw_text_with_control()</b> function with the drawing control object <b>control</b>. <b>glyphs</b> is an array of objects to store the information, and <b>array_size</b> is the array size.</p>
<p>If <b>array_size</b> is large enough to cover all glyphs, it stores the number of actually filled elements in the place pointed by <b>num_glyphs_return</b>, and returns 0.</p>
<p>Otherwise, it stores the required array size in the place pointed by <b>num_glyphs_return</b>, and returns -1. <br/>
</p> <h2>SEE ALSO</h2>
<p><b>MDrawGlyph</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
