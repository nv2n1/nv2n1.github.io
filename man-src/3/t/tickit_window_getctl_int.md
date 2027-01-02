---
title: "tickit_window_getctl_int(3)"
name: "tickit_window_getctl_int"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_getctl_int/"
description: "tickit_window_setctl_int- set an integer window control"
---

<p>tickit_window_setctl_int- set an integer window control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_window_getctl_int(TickitWindow *tt, TickitWindowCtl ctl, int *value);
bool tickit_window_setctl_int(TickitWindow *tt, TickitWindowCtl ctl, int value);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_setctl_int</b>() performs a window control operation, setting the value of a numeric window control option. <b>tickit_window_getctl_int</b>() obtains the value of a window control setting.</p>
<p>For the list of possible <b>TickitWindowCtl</b> values and their meanings, see <b>tickit_window</b>(7).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_window_getctl_int</b>() returns a true value if it recognised the requested control and managed to return the current value of it; false if not. <b>tickit_window_setctl_int</b>() returns a true value if it recognised the requested control and managed to request the window to change it; false if not.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window</b>(7), <b>tickit</b>(7)</p>
