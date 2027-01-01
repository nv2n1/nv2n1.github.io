---
title: "mdraw_default_line_break(3)"
name: "mdraw_default_line_break"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_default_line_break/"
description: "mdraw_default_line_break –"
---

<p>mdraw_default_line_break –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_default_line_break (MText * mt, int pos, int from, int to, int line, int y)</code></pre><h2>DESCRIPTION</h2>
<p>Calculate a line breaking position. The function <b>mdraw_default_line_break()</b> calculates a line breaking position based on the line number <b>line</b> and the coordinate <b>y</b>, when a line is too long to fit within the width limit. <b>pos</b> is the position of the character next to the last one that fits within the limit. <b>from</b> is the position of the first character of the line, and <b>to</b> is the position of the last character displayed on the line if there were not width limit. <b>line</b> and <b>y</b> are reset to 0 when a line is broken by a newline character, and incremented each time when a long line is broken because of the width limit.</p> <h2>RETURN VALUE</h2>
<p>This function returns a character position to break the line.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
