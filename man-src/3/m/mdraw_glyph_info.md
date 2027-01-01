---
title: "mdraw_glyph_info(3)"
name: "mdraw_glyph_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_glyph_info/"
description: "mdraw_glyph_info –"
---

<p>mdraw_glyph_info –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_glyph_info (MFrame * frame, MText * mt, int from, int pos, MDrawControl * control, MDrawGlyphInfo * info)</code></pre><h2>DESCRIPTION</h2>
<p>Compute information about a glyph. The <b>mdraw_glyph_info()</b> function computes information about a glyph that covers a character at position <b>pos</b> of the M-text <b>mt</b> assuming that the text is drawn from the character at <b>from</b> of <b>mt</b> on a window of frame <b>frame</b> using the <b>mdraw_text_with_control()</b> function with the drawing control object <b>control</b>.</p>
<p>The information is stored in the members of <b>info</b>. <br/>
</p> <h2>SEE ALSO</h2>
<p><b>MDrawGlyphInfo</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
