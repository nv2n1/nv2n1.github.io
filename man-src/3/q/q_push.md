---
title: "q_push(3)"
name: "q_push"
section: "3"
letter: "q"
url: "/docs/linux/man/3-q_push/"
description: "q_push – push a job onto a smolq queue"
---

<p>q_push – push a job onto a smolq queue</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/q.h&gt;
int  q_push(q_t *q, void *(*f)(void *), void *restrict arg);
int  q_trypush(q_t *q, void *(*f)(void *), void *restrict arg);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>q_push</b>() pushes <i>f</i> onto the queue <i>q</i> with argument <i>arg.</i></p>
<p><b>q_trypush</b>() is the same as <b>q_push</b>() except that if the queue writer lock cannot be immediately obtained, then the call returns an error (<i>errno</i> set to <b>EAGAIN</b>) instead of blocking.</p> <h2>RETURN VALUE</h2>
<p>The <b>q_push</b>() function returns zero on success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>( <b>q_trypush</b>()) The operation could not be performed without blocking. (i.e., the queue was full).</dd>
</dl>
<p>The function can also fail with the errors for <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3) or <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>q_job_seek</b>(3), <b>q_pool_create</b>(3), <b>q_pool_destroy</b>(3), <b>q_init</b>(3), <b>q_free</b>(3), <b>q_wait</b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3)</p>
