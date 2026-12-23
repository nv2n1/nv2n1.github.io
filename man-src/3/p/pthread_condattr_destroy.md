---
title: "pthread_condattr_destroy(3)"
name: "pthread_condattr_destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_condattr_destroy/"
description: "pthread_condattr_init, pthread_condattr_destroy – condition creation attributes"
---

<p>pthread_condattr_init, pthread_condattr_destroy – condition creation attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_condattr_init(pthread_condattr_t
    *attr); int pthread_condattr_destroy(pthread_condattr_t
    *attr);</code></pre><h2>DESCRIPTION</h2>
<p>Condition attributes can be specified at condition creation time, by passing a condition attribute object as second argument to <b>pthread_cond_init</b>(3). Passing NULL is equivalent to passing a condition attribute object with all attributes set to their default values.</p>
<p>The LinuxThreads implementation supports no attributes for conditions. The functions on condition attributes are included only for compliance with the POSIX standard.</p>
<p><b>pthread_condattr_init</b>() initializes the condition attribute object <i>attr</i> and fills it with default values for the attributes. <b>pthread_condattr_destroy</b>() destroys a condition attribute object, which must not be reused until it is reinitialized. Both functions do nothing in the LinuxThreads implementation.</p> <h2>RETURN VALUE</h2>
<p><b>pthread_condattr_init</b>() and <b>pthread_condattr_destroy</b>() always return 0.</p> <h2>SEE ALSO</h2>
<p><b>pthread_cond_init</b>(3).</p>
