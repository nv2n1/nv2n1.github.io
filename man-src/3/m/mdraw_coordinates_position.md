---
title: "mdraw_coordinates_position(3)"
name: "mdraw_coordinates_position"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_coordinates_position/"
description: "mdraw_coordinates_position –"
---

<p>mdraw_coordinates_position –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_coordinates_position (MFrame * frame, MText * mt, int from, int to, int x_offset, int y_offset, MDrawControl * control)</code></pre><h2>DESCRIPTION</h2>
<p>Return the character position nearest to the coordinates. The <b>mdraw_coordinates_position()</b> function checks which character is to be drawn at coordinate (<b>x</b>, <b>y</b>) when the text between <b>from</b> and <b>to</b> of M-text <b>mt</b> is drawn at the coordinate (0, 0) using the <b>mdraw_text_with_control()</b> function with the drawing control object <b>control</b>. Here, the character position means the number of characters that precede the character in question in <b>mt</b>, that is, the character position of the first character is 0.</p>
<p><b>frame</b> is used only to get the default face information.</p> <h2>RETURN VALUE</h2>
<p>If the glyph image of a character covers coordinate (<b>x</b>, <b>y</b>), <b>mdraw_coordinates_position()</b> returns the character position of that character.</p><p>If <b>y</b> is less than the minimum Y-coordinate of the drawn area, it returns <b>from</b>.</p>
<p>If <b>y</b> is greater than the maximum Y-coordinate of the drawn area, it returns <b>to</b>.</p>
<p>If <b>y</b> fits in with the drawn area but <b>x</b> is less than the minimum X-coordinate, it returns the character position of the first character drawn on the line <b>y</b>.</p>
<p>If <b>y</b> fits in with the drawn area but <b>x</b> is greater than the maximum X-coordinate, it returns the character position of the last character drawn on the line <b>y</b>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
