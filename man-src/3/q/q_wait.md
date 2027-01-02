---
title: "q_wait(3)"
name: "q_wait"
section: "3"
letter: "q"
url: "/docs/linux/man/3-q_wait/"
description: "q_wait – return the next job from the queue, when available"
---

<p>q_wait – return the next job from the queue, when available</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/q.h&gt;
int q_wait(q_t *q, q_job_t *job);
int q_trywait(q_t *q, q_job_t *job);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>q_wait</b>() atomically fetches the next <i>job</i> in <i>q</i> and sets the <i>job</i> pointer to it. The call blocks until a job is available.</p>
<p><b>q_trywait</b>() is the same as <b>q_wait</b>() except that if the queue read lock cannot be immediately obtained, then the call returns an error (<i>errno</i> set to <b>EAGAIN</b>) instead of blocking.</p> <h2>RETURN VALUE</h2>
<p>The <b>q_push</b>() function returns zero on success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The function can also fail with the errors for <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3) or <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>q_job_seek</b>(3), <b>q_pool_create</b>(3), <b>q_pool_destroy</b>(3), <b>q_init</b>(3), <b>q_free</b>(3), <b>q_push</b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3)</p>
