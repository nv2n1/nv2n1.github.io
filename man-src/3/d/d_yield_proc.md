---

title: "d_yield_proc(3)"
name: "d_yield_proc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-d_yield_proc/"
description: "d_yield_proc – Invisible dialog procedure that yields CPU time slices. Allegro game programming library."
---

<p>d_yield_proc – Invisible dialog procedure that yields CPU time slices. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int d_yield_proc(int msg, DIALOG *d, int c);</code></pre><h2>DESCRIPTION</h2>
<p>An invisible helper object that yields time slices for the scheduler (if the system supports it) when the GUI has nothing to do but waiting for user actions. You should put one instance of this object in each dialog array because it may be needed on systems with an unusual scheduling algorithm (for instance QNX) in order to make the GUI fully responsive.</p>
 <h2>SEE ALSO</h2>
<p><b>rest</b>(3alleg4), <b>exgui</b>(3alleg4)</p>
