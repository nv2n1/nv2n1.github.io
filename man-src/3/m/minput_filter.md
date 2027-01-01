---
title: "minput_filter(3)"
name: "minput_filter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_filter/"
description: "minput_filter –"
---

<p>minput_filter –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int minput_filter (MInputContext * ic, MSymbol key, void * arg)</code></pre><h2>DESCRIPTION</h2>
<p>Filter an input key. The <b>minput_filter()</b> function filters input key <b>key</b> according to input context <b>ic</b>, and calls callback functions corresponding to <b>Minput_preedit_draw</b>, <b>Minput_status_draw</b>, and <b>Minput_candidates_draw</b> if the preedit text, the status, and the current candidate are changed respectively.</p>
<p>To make the input method commit the current preedit text (if any) and shift to the initial state, call this function with <b>Mnil</b> as <b>key</b>.</p>
<p>To inform the input method about the focus-out event, call this function with <b>Minput_focus_out</b> as <b>key</b>.</p>
<p>To inform the input method about the focus-in event, call this function with <b>Minput_focus_in</b> as <b>key</b>.</p>
<p>To inform the input method about the focus-move event (i.e. input spot change within the same input context), call this function with <b>Minput_focus_move</b> as <b>key</b>.</p> <h2>RETURN VALUE</h2>
<p>If <b>key</b> is filtered out, this function returns 1. In that case, the caller should discard the key. Otherwise, it returns 0, and the caller should handle the key, for instance, by calling the function <b>minput_lookup()</b> with the same key.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
