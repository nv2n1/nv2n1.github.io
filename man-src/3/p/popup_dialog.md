---
title: "popup_dialog(3)"
name: "popup_dialog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-popup_dialog/"
description: "popup_dialog – do_dialog() used for popup dialogs. Allegro game programming library."
---

<p>popup_dialog – do_dialog() used for popup dialogs. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int popup_dialog(DIALOG *dialog, int focus_obj);</code></pre><h2>DESCRIPTION</h2>
<p>Like do_dialog(), but it stores the data on the screen before drawing the dialog and restores it when the dialog is closed. The screen area to be stored is calculated from the dimensions of the first object in the dialog, so all the other objects should lie within this one.</p>
 <h2>SEE ALSO</h2>
<p><b>do_dialog</b>(3alleg4)</p>
