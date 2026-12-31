---
title: "object_message(3)"
name: "object_message"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object_message/"
description: "object_message – Sends a message to an object and returns the answer. Allegro game programming library."
---

<p>object_message – Sends a message to an object and returns the answer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int object_message(DIALOG *dialog, int msg, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Sends a message to an object and returns the answer it has generated. Remember that the first parameter is the dialog object (not a whole array) that you wish to send the message to. For example, to make the second object in a dialog draw itself, you might write:</p>

<pre>   object_message(&amp;dialog[1], MSG_DRAW, 0);
   </pre><p>The function will take care of scaring and unscaring the mouse if the message is MSG_DRAW.</p> <h2>SEE ALSO</h2>
<p><b>dialog_message</b>(3alleg4), <b>scare_mouse</b>(3alleg4), <b>scare_mouse_area</b>(3alleg4), <b>unscare_mouse</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exrgbhsv</b>(3alleg4)</p>
