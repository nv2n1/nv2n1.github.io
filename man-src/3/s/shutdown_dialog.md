---
title: "shutdown_dialog(3)"
name: "shutdown_dialog"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shutdown_dialog/"
description: "shutdown_dialog – Destroys a dialog player returned by init_dialog(). Allegro game programming library."
---

<p>shutdown_dialog – Destroys a dialog player returned by init_dialog(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int shutdown_dialog(DIALOG_PLAYER *player);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys a dialog player object returned by init_dialog(), returning the object that caused it to exit (this is the same as the return value from do_dialog()).</p>
 <h2>SEE ALSO</h2>
<p><b>init_dialog</b>(3alleg4)</p>
