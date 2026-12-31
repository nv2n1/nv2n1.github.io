---
title: "poll_mouse(3)"
name: "poll_mouse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poll_mouse/"
description: "poll_mouse – Polls the mouse. Allegro game programming library."
---

<p>poll_mouse – Polls the mouse. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int poll_mouse();</code></pre><h2>DESCRIPTION</h2>
<p>Wherever possible, Allegro will read the mouse input asynchronously (ie. from inside an interrupt handler), but on some platforms that may not be possible, in which case you must call this routine at regular intervals to update the mouse state variables. To help you test your mouse polling code even if you are programming on a platform that doesn't require it, after the first time that you call this function Allegro will switch into polling mode, so from that point onwards you will have to call this routine in order to get any mouse input at all, regardless of whether the current driver actually needs to be polled or not.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success, or a negative number on failure (ie. no mouse driver installed).</p>
 <h2>SEE ALSO</h2>
<p><b>mouse_needs_poll</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>mouse_x</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exmouse</b>(3alleg4), <b>exshade</b>(3alleg4), <b>exspline</b>(3alleg4), <b>extrans</b>(3alleg4)</p>
