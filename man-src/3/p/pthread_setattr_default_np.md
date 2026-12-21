---
title: "pthread_setattr_default_np(3)"
name: "pthread_setattr_default_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_setattr_default_np/"
description: "pthread_getattr_default_np, pthread_setattr_default_np – get or set default thread-creation attributes"
---

<p>pthread_getattr_default_np, pthread_setattr_default_np – get or set default thread-creation attributes</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;pthread.h&gt;
int pthread_getattr_default_np(pthread_attr_t *attr);
int pthread_setattr_default_np(const pthread_attr_t *attr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_setattr_default_np</b>() function sets the default attributes used for creation of a new thread—that is, the attributes that are used when <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) is called with a second argument that is NULL. The default attributes are set using the attributes supplied in <i>*attr</i>, a previously initialized thread attributes object. Note the following details about the supplied attributes object:</p>
<dl> 
<dt>•</dt> 
<dd>The attribute settings in the object must be valid.</dd> 
<dt>•</dt> 
<dd>The <i>stack address</i> attribute must not be set in the object.</dd> 
<dt>•</dt> 
<dd>Setting the <i>stack size</i> attribute to zero means leave the default stack size unchanged.</dd>
</dl>
<p>The <b>pthread_getattr_default_np</b>() function initializes the thread attributes object referred to by <i>attr</i> so that it contains the default attributes used for thread creation.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pthread_setattr_default_np</b>()) One of the attribute settings in <i>attr</i> is invalid, or the stack address attribute is set in <i>attr</i>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>(<b>pthread_setattr_default_np</b>()) Insufficient memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_getattr_default_np (), pthread_setattr_default_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in their names.</p> <h2>HISTORY</h2>
<p>glibc 2.18.</p> <h2>EXAMPLES</h2>
<p>The program below uses <b>pthread_getattr_default_np</b>() to fetch the default thread-creation attributes and then displays various settings from the returned thread attributes object. When running the program, we see the following output:</p>

<pre>$<b> ./a.out</b>;
Stack size:          8388608
Guard size:          4096
Scheduling policy:   SCHED_OTHER
Scheduling priority: 0
Detach state:        JOINABLE
Inherit scheduler:   INHERIT
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;pthread.h&gt;
#include &lt;sched.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
static void
display_pthread_attr(pthread_attr_t *attr)
{
    int s;
    size_t stacksize;
    size_t guardsize;
    int policy;
    struct sched_param schedparam;
    int detachstate;
    int inheritsched;
    s = pthread_attr_getstacksize(attr, &amp;stacksize);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_getstacksize&quot;);
    printf(&quot;Stack size:          %zu\n&quot;, stacksize);
    s = pthread_attr_getguardsize(attr, &amp;guardsize);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_getguardsize&quot;);
    printf(&quot;Guard size:          %zu\n&quot;, guardsize);
    s = pthread_attr_getschedpolicy(attr, &amp;policy);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_getschedpolicy&quot;);
    printf(&quot;Scheduling policy:   %s\n&quot;,
           (policy == SCHED_FIFO) ? &quot;SCHED_FIFO&quot; :
           (policy == SCHED_RR) ? &quot;SCHED_RR&quot; :
           (policy == SCHED_OTHER) ? &quot;SCHED_OTHER&quot; : &quot;[unknown]&quot;);
    s = pthread_attr_getschedparam(attr, &amp;schedparam);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_getschedparam&quot;);
    printf(&quot;Scheduling priority: %d\n&quot;, schedparam.sched_priority);
    s = pthread_attr_getdetachstate(attr, &amp;detachstate);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_getdetachstate&quot;);
    printf(&quot;Detach state:        %s\n&quot;,
           (detachstate == PTHREAD_CREATE_DETACHED) ? &quot;DETACHED&quot; :
           (detachstate == PTHREAD_CREATE_JOINABLE) ? &quot;JOINABLE&quot; :
           &quot;???&quot;);
    s = pthread_attr_getinheritsched(attr, &amp;inheritsched);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_attr_getinheritsched&quot;);
    printf(&quot;Inherit scheduler:   %s\n&quot;,
           (inheritsched == PTHREAD_INHERIT_SCHED) ? &quot;INHERIT&quot; :
           (inheritsched == PTHREAD_EXPLICIT_SCHED) ? &quot;EXPLICIT&quot; :
           &quot;???&quot;);
}
int
main(void)
{
    int s;
    pthread_attr_t attr;
    s = pthread_getattr_default_np(&amp;attr);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_getattr_default_np&quot;);
    display_pthread_attr(&amp;attr);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_getaffinity_np/">pthread_attr_getaffinity_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getdetachstate/">pthread_attr_getdetachstate</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getguardsize/">pthread_attr_getguardsize</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getinheritsched/">pthread_attr_getinheritsched</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getschedparam/">pthread_attr_getschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getschedpolicy/">pthread_attr_getschedpolicy</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getscope/">pthread_attr_getscope</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getstack/">pthread_attr_getstack</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getstackaddr/">pthread_attr_getstackaddr</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_getstacksize/">pthread_attr_getstacksize</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
