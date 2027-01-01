---
title: "active_dialog(3)"
name: "active_dialog"
section: "3"
letter: "a"
url: "/docs/linux/man/3-active_dialog/"
description: "active_dialog – Global pointer to the most recent activated dialog. Allegro game programming library."
---

<p>active_dialog – Global pointer to the most recent activated dialog. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern DIALOG *active_dialog;</code></pre><h2>DESCRIPTION</h2>
<p>Global pointer to the most recent activated dialog. This may be useful if an object needs to iterate through a list of all its siblings.</p>
 <h2>SEE ALSO</h2>
<p><b>do_dialog</b>(3alleg4), <b>init_dialog</b>(3alleg4), <b>broadcast_dialog_message</b>(3alleg4)</p>
