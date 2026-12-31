---

title: "dialog(3)"
name: "dialog"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dialog/"
description: "DIALOG – Stores a GUI description. Allegro game programming library."
---

<p>DIALOG – Stores a GUI description. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct DIALOG</code></pre><h2>DESCRIPTION</h2>
<pre>   int (*proc)(int, DIALOG *, int); - dialog procedure
                                      (message handler)
   int x, y, w, h;       - position and size of the object
   int fg, bg;           - foreground and background colors
   int key;              - ASCII keyboard shortcut
   int flags;            - flags about the status of the object
   int d1, d2;           - whatever you want to use them for
   void *dp, *dp2, *dp3; - pointers to more object-specific data
   </pre>
<p>This is the structure which contains a GUI object. Read chapter &quot;GUI routines&quot; for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>do_dialog</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exgui</b>(3alleg4), <b>exrgbhsv</b>(3alleg4)</p>
