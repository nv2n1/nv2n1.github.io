---
title: "q_job_seek(3)"
name: "q_job_seek"
section: "3"
letter: "q"
url: "/docs/linux/man/3-q_job_seek/"
description: "q_job_seek – wait for and execute jobs from a smolq queue"
---

<p>q_job_seek – wait for and execute jobs from a smolq queue</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/q.h&gt;
void *q_job_seek(void *arg);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>q_job_seek</b>() function atomically fetches the next <i>job</i> in <i>q</i> and executes it before looping and repeating. This is intended to be used as the start_routine for <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) or used as the function <i>f</i> when calling <b>q_pool_create</b>(3).</p>
<p>The function loops indefinitely until the thread is cancelled with <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3) or <b>q_pool_destroy</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>q_job_seek</b>() function returns the same pointer <i>arg</i> that was passed to it.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>q_pool_create</b>(3), <b>q_pool_destroy</b>(3), <b>q_init</b>(3), <b>q_free</b>(3), <b>q_push</b>(3), <b>q_wait</b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3)</p>
