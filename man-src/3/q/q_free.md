---
title: "q_free(3)"
name: "q_free"
section: "3"
letter: "q"
url: "/docs/linux/man/3-q_free/"
description: "q_init, q_free – initialize and free queue"
---

<p>q_init, q_free – initialize and free queue</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/q.h&gt;
int q_init(q_t *q);
int q_free(q_t *q);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>q_init</b>() function initializes smolq queue <i>q</i>.</p>
<p>You will be surprised to learn that <b>q_free</b>() is the corresponding function to free a queue so initialized.</p> <h2>RETURN VALUE</h2>
<p>These functions return zero on success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>q_init</b>() may fail when initializing the queue semaphore. <b>q_free</b>() may fail when destroying the queue semaphore. See <b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3) and <b><a href="/docs/linux/man/3-sem_destroy/">sem_destroy</a></b>(3) for the relevant error codes.</p> <h2>SEE ALSO</h2>
<p><b>q_job_seek</b>(3), <b>q_pool_create</b>(3), <b>q_pool_destroy</b>(3), <b>q_push</b>(3), <b>q_wait</b>(3), <b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3), <b><a href="/docs/linux/man/3-sem_destroy/">sem_destroy</a></b>(3)</p>
