---

title: "iv_quit(3)"
name: "iv_quit"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_quit/"
description: "iv_quit – signal ivykis to exit the main loop"
---

<p>iv_quit – signal ivykis to exit the main loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
void iv_quit(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_quit</b> signals ivykis to exit the current thread's main loop.</p>
<p>If called from any callback function, <b>iv_quit</b> will cause the <b><a href="/docs/linux/man/3-iv_main/">iv_main</a></b>(3) function called from the current thread to return. It is not meant to be used casually.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3)</p>
