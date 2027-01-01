---
title: "minput_set_spot(3)"
name: "minput_set_spot"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_set_spot/"
description: "minput_set_spot –"
---

<p>minput_set_spot –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void minput_set_spot (MInputContext * ic, int x, int y, int ascent, int descent, int fontsize, MText * mt, int pos)</code></pre><h2>DESCRIPTION</h2>
<p>Set the spot of the input context. The <b>minput_set_spot()</b> function sets the spot of input context <b>ic</b> to coordinate (<b>x</b>, <b>y</b> ) with the height specified by <b>ascent</b> and <b>descent</b> . The semantics of these values depends on the input method driver.</p>
<p>For instance, a driver designed to work in a CUI environment may use <b>x</b> and <b>y</b> as the column- and row numbers, and may ignore <b>ascent</b> and <b>descent</b> . A driver designed to work in a window system may interpret <b>x</b> and <b>y</b> as the pixel offsets relative to the origin of the client window, and may interpret <b>ascent</b> and <b>descent</b> as the ascent- and descent pixels of the line at (<b>x</b> . <b>y</b> ).</p>
<p><b>fontsize</b> specifies the fontsize of preedit text in 1/10 point.</p>
<p><b>mt</b> and <b>pos</b> are the M-text and the character position at the spot. <b>mt</b> may be NULL, in which case, the input method cannot get information about the text around the spot.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
