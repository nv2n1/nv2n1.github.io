---

title: "iv_thread_set_debug_state(3)"
name: "iv_thread_set_debug_state"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_thread_set_debug_state/"
description: "iv_thread_create, iv_thread_set_debug_state – ivykis thread convenience functions"
---

<p>iv_thread_create, iv_thread_set_debug_state – ivykis thread convenience functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_thread.h&gt;
int iv_thread_create(const char *name, void (*start_routine)(void *), void *arg);
void iv_thread_set_debug_state(int state);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_thread_create</b> is a wrapper around <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) which will maintain an ivykis main loop reference in the calling thread (which must be an <b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3) thread, i.e. have had <b><a href="/docs/linux/man/3-iv_init/">iv_init</a></b>(3) called in it) for as long as the created thread is alive.</p>
<p>Maintaining a reference on the calling thread's ivykis event loop makes sure that the calling thread will not return from its ivykis main loop before the created thread exits, as that could cause cleanup still happening in the created thread to be interrupted when the calling thread subsequently calls <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3).</p>
<p>The created thread need not be an ivykis thread.</p>
<p>Enabling debugging by calling <b>iv_thread_set_debug</b> with a nonzero argument will print a debug message to standard error whenever a thread is created via <b>iv_thread_create,</b> whenever a thread so created terminates, and whenever destruction of such a thread is signaled back to the calling thread.</p>
<p>For inter-thread signaling, <b>iv_thread</b> uses <b><a href="/docs/linux/man/3-iv_event/">iv_event</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_event/">iv_event</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3)</p>
