---
title: "remove_timer(3)"
name: "remove_timer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remove_timer/"
description: "remove_timer – Removes the Allegro time handler."
---

<p>remove_timer – Removes the Allegro time handler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void remove_timer();</code></pre><h2>DESCRIPTION</h2>
<p>Removes the Allegro timer handler (and, under DOS, passes control of the clock back to the operating system). You don't normally need to bother calling this, because allegro_exit() will do it for you.</p>
 <h2>SEE ALSO</h2>
<p><b>install_timer</b>(3alleg4), <b>allegro_exit</b>(3alleg4)</p>
