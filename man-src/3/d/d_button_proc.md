---

title: "d_button_proc(3)"
name: "d_button_proc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-d_button_proc/"
description: "d_button_proc – Dialog procedure implementing a button object. Allegro game programming library."
---

<p>d_button_proc – Dialog procedure implementing a button object. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int d_button_proc(int msg, DIALOG *d, int c);</code></pre><h2>DESCRIPTION</h2>
<p>A button object (the dp field points to the text string). This object can be selected by clicking on it with the mouse or by pressing its keyboard shortcut. If the D_EXIT flag is set, selecting it will close the dialog, otherwise it will toggle on and off. Like d_text_proc(), ampersands can be used to display the keyboard shortcut of the button.</p>
 <h2>SEE ALSO</h2>
<p><b>excustom</b>(3alleg4), <b>exgui</b>(3alleg4)</p>
