---
title: "mdraw_image_text(3)"
name: "mdraw_image_text"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_image_text/"
description: "mdraw_image_text –"
---

<p>mdraw_image_text –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_image_text (MFrame * frame, MDrawWindow win, int x, int y, MText * mt, int from, int to)</code></pre><h2>DESCRIPTION</h2>
<p>Draw an M-text on a window as an image. The <b>mdraw_image_text()</b> function draws the text between <b>from</b> and <b>to</b> of M-text <b>mt</b> as image on window <b>win</b> of frame <b>frame</b> at coordinate (<b>x</b>, <b>y</b>).</p>
<p>The way to draw a text is the same as in <b>mdraw_text()</b> except that this function also draws the background with the color specified by faces.</p>
<p>This function is the counterpart of XDrawImageString(), XmbDrawImageString(), and XwcDrawImageString() functions in the X Window System.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mdraw_image_text()</b> returns 0. If an error is detected, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mdraw_text()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
