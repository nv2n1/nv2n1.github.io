---

title: "iv_main(3)"
name: "iv_main"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_main/"
description: "iv_main – enter the ivykis main loop"
---

<p>iv_main – enter the ivykis main loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
void iv_main(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_main</b> enters the current thread's ivykis main loop.</p>
<p>The ivykis main loop consists of checking the status of the registered file descriptors, timers and tasks, and either calling callback functions corresponding to active objects, or blocking until an event arrives.</p>
<p>Each thread that wants to use ivykis must individually call <b>iv_main</b> to enter the ivykis main loop -- but only after having called <b><a href="/docs/linux/man/3-iv_init/">iv_init</a></b>(3) earlier.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3), <b><a href="/docs/linux/man/3-iv_quit/">iv_quit</a></b>(3)</p>
