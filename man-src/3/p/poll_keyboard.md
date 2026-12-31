---
title: "poll_keyboard(3)"
name: "poll_keyboard"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poll_keyboard/"
description: "poll_keyboard – Polls the keyboard. Allegro game programming library."
---

<p>poll_keyboard – Polls the keyboard. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int poll_keyboard();</code></pre><h2>DESCRIPTION</h2>
<p>Wherever possible, Allegro will read the keyboard input asynchronously (ie. from inside an interrupt handler), but on some platforms that may not be possible, in which case you must call this routine at regular intervals to update the keyboard state variables.</p>
<p>To help you test your keyboard polling code even if you are programming on a platform that doesn't require it, after the first time that you call this function Allegro will switch into polling mode, so from that point onwards you will have to call this routine in order to get any keyboard input at all, regardless of whether the current driver actually needs to be polled or not.</p>
<p>The keypressed(), readkey(), and ureadkey() functions call poll_keyboard() automatically, so you only need to use this function when accessing the key[] array and key_shifts variable.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success, or a negative number on failure (ie. no keyboard driver installed).</p>
 <h2>SEE ALSO</h2>
<p><b>keyboard_needs_poll</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>key</b>(3alleg4), <b>key_shifts</b>(3alleg4), <b>excamera</b>(3alleg4), <b>exsample</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
