---
title: "d_text_list_proc(3)"
name: "d_text_list_proc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-d_text_list_proc/"
description: "d_text_list_proc – Dialog procedure implementing a list box object with type ahead. Allegro game programming library."
---

<p>d_text_list_proc – Dialog procedure implementing a list box object with type ahead. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int d_text_list_proc(int msg, DIALOG *d, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Like d_list_proc, but allows the user to type in the first few characters of a listbox entry in order to select it. Uses dp3 internally, so you mustn't store anything important there yourself.</p>
 <h2>SEE ALSO</h2>
<p><b>exgui</b>(3alleg4)</p>
