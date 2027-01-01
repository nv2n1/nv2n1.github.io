---
title: "mdraw_text_with_control(3)"
name: "mdraw_text_with_control"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdraw_text_with_control/"
description: "mdraw_text_with_control –"
---

<p>mdraw_text_with_control –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mdraw_text_with_control (MFrame * frame, MDrawWindow win, int x, int y, MText * mt, int from, int to, MDrawControl * control)</code></pre><h2>DESCRIPTION</h2>
<p>Draw an M-text on a window with fine control. The <b>mdraw_text_with_control()</b> function draws the text between <b>from</b> and <b>to</b> of M-text <b>mt</b> on windows <b>win</b> of frame <b>frame</b> at coordinate (<b>x</b>, <b>y</b>).</p>
<p>The way to draw a text is the same as in <b>mdraw_text()</b> except that this function also follows what specified in the drawing control object <b>control</b>.</p>
<p>For instance, if &lt;two_dimensional&gt; of <b>control</b> is nonzero, this function draw an M-text 2-dimensionally, i.e., newlines in M-text breaks lines and the following characters are drawn in the next line. See the documentation of the structure @ <b>MDrawControl</b> for more detail.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
