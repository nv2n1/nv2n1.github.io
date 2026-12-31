---

title: "iv_deinit(3)"
name: "iv_deinit"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_deinit/"
description: "iv_init, iv_deinit, iv_inited – initialise and deinitialise ivykis"
---

<p>iv_init, iv_deinit, iv_inited – initialise and deinitialise ivykis</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
void iv_init(void);
void iv_deinit(void);
int iv_inited(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_init</b> initialises the current thread's ivykis event loop.</p>
<p>Each thread that wants to use ivykis must call <b>iv_init</b> before any other ivykis functions are called.</p>
<p>The very first call to <b>iv_init</b> in a process must run to completion before other threads are allowed to call <b>iv_init,</b> but subsequent calls to <b>iv_init</b> can be done concurrently.</p>
<p><b>iv_deinit</b> frees all resources allocated by ivykis in this thread, and should be called before this thread exits.</p>
<p><b>iv_inited</b> returns true if <b>iv_init</b> has been called in this thread. After <b>iv_deinit</b> is called, it will return false.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3)</p>
