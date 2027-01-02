---
title: "q_pool_destroy(3)"
name: "q_pool_destroy"
section: "3"
letter: "q"
url: "/docs/linux/man/3-q_pool_destroy/"
description: "q_pool_create, q_pool_destroy – initialize and destroy thread pools"
---

<p>q_pool_create, q_pool_destroy – initialize and destroy thread pools</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/q.h&gt;
int q_pool_create(pthread_t tid[], int nthreads, void *(*f)(void *), void *restrict arg);
int q_pool_destroy(pthread_t tid[], int nthreads);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>q_pool_create</b>() function creates a thread pool of <i>nthreads</i> threads, using <i>f</i> and <i>arg</i> as the start_routine and argument for each thread.</p>
<p><b>q_pool_create</b>() is designed for use with <b>q_job_seek</b>(3) to start a thread pool of workers to process jobs from a smolq queue.</p>
<p>The <b>q_pool_destroy</b>() function is called to cancel and reap the threads created with <b>q_pool_create</b>(3).</p>
<p><i>tid</i> must be an array of pthread_t of size <i>nthreads</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return zero on success. On error, the number of threads that failed to start or stop is returned and <i>errno</i> is set to indicate the error.</p>
<p>If <b>q_pool_create</b>() successfully starts any threads, these are not cancelled if there is a failure starting a later thread. Call <b>q_pool_destroy</b>(3) to destroy the created threads when done, passing <i>nthreads</i> minus the return value from the failed call to <b>q_pool_create</b>() to stop the running threads.</p> <h2>ERRORS</h2>
<p><b>q_pool_create</b>() may fail with any of the errors for <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>q_job_seek</b>(3), <b>q_push</b>(3), <b>q_wait</b>(3), <b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3), <b><a href="/docs/linux/man/3-sem_destroy/">sem_destroy</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3)</p>
