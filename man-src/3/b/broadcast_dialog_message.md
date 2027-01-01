---
title: "broadcast_dialog_message(3)"
name: "broadcast_dialog_message"
section: "3"
letter: "b"
url: "/docs/linux/man/3-broadcast_dialog_message/"
description: "broadcast_dialog_message – Broadcasts a message to all the objects in the active dialog. Allegro game programming library."
---

<p>broadcast_dialog_message – Broadcasts a message to all the objects in the active dialog. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int broadcast_dialog_message(int msg, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Broadcasts a message to all the objects in the active dialog. If any of the dialog procedures return values other than D_O_K, it returns that value.</p>
 <h2>SEE ALSO</h2>
<p><b>dialog_message</b>(3alleg4), <b>active_dialog</b>(3alleg4)</p>
