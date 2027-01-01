---
title: "d_radio_proc(3)"
name: "d_radio_proc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-d_radio_proc/"
description: "d_radio_proc – Dialog procedure implementing a radio button object. Allegro game programming library."
---

<p>d_radio_proc – Dialog procedure implementing a radio button object. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int d_radio_proc(int msg, DIALOG *d, int c);</code></pre><h2>DESCRIPTION</h2>
<p>A radio button object. A dialog can contain any number of radio button groups: selecting a radio button causes other buttons within the same group to be deselected. The dp field points to the text string, d1 specifies the group number, and d2 is the button style (0=circle, 1=square).</p>
 <h2>SEE ALSO</h2>
<p><b>exgui</b>(3alleg4)</p>
