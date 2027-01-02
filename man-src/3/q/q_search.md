---
title: "q_search(3)"
name: "q_search"
section: "3"
letter: "q"
url: "/docs/linux/man/3-q_search/"
description: "q_search – search for an entry in a smolq queue"
---

<p>q_search – search for an entry in a smolq queue</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/q.h&gt;
int  q_search(q_t *q, void *(*f)(void *), void *restrict arg);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>q_search</b>() searches the queue <i>q</i> to find an entry that matches both <i>f</i> and <i>arg</i>.</p>
<p>No locks, so readers may read while we're searching, and writers may write. If something is read while we search, we will still return a positive match for that item, even though it is no longer in the queue. If a writer writes we will not notice that write. If this is a problem, for a particular use-case, an external lock will be required.</p> <h2>RETURN VALUE</h2>
<p>The <b>q_push</b>() function returns 1 if found, zero if not found. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The function can fail with any of the errors for <b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>q_job_seek</b>(3), <b>q_pool_create</b>(3), <b>q_pool_destroy</b>(3), <b>q_init</b>(3), <b>q_free</b>(3), <b>q_push</b>(3), <b>q_wait</b>(3), <b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3).</p>
