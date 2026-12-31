---

title: "dialog_message(3)"
name: "dialog_message"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dialog_message/"
description: "dialog_message – Sends a message to all the objects in an array. Allegro game programming library."
---

<p>dialog_message – Sends a message to all the objects in an array. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int dialog_message(DIALOG *dialog, int msg, int c, int *obj);</code></pre><h2>DESCRIPTION</h2>
<p>Sends a message to all the objects in an array. If any of the dialog procedures return values other than D_O_K, it returns the value and sets obj to the index of the object which produced it.</p>
 <h2>SEE ALSO</h2>
<p><b>object_message</b>(3alleg4), <b>broadcast_dialog_message</b>(3alleg4)</p>
