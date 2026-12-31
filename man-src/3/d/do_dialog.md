---

title: "do_dialog(3)"
name: "do_dialog"
section: "3"
letter: "d"
url: "/docs/linux/man/3-do_dialog/"
description: "do_dialog – Basic dialog manager function. Allegro game programming library."
---

<p>do_dialog – Basic dialog manager function. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int do_dialog(DIALOG *dialog, int focus_obj);</code></pre><h2>DESCRIPTION</h2>
<p>The basic dialog manager function. This displays a dialog (an array of dialog objects, terminated by one with a NULL dialog procedure), and sets the input focus to the focus_obj (-1 if you don't want anything to have the focus). It interprets user input and dispatches messages as they are required, until one of the dialog procedures tells it to close the dialog, at which point it returns the index of the object that caused it to exit, or until ESC is pressed, at which point it returns -1.</p>
 <h2>SEE ALSO</h2>
<p><b>popup_dialog</b>(3alleg4), <b>init_dialog</b>(3alleg4), <b>centre_dialog</b>(3alleg4), <b>set_dialog_color</b>(3alleg4), <b>find_dialog_focus</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exgui</b>(3alleg4), <b>exrgbhsv</b>(3alleg4)</p>
