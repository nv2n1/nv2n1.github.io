---
title: "pthread_cleanup_pop_restore_np(3)"
name: "pthread_cleanup_pop_restore_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_cleanup_pop_restore_np/"
description: "pthread_cleanup_push_defer_np, pthread_cleanup_pop_restore_np – push and pop thread cancelation clean-up handlers while saving cancelability type"
---

<p>pthread_cleanup_push_defer_np, pthread_cleanup_pop_restore_np – push and pop thread cancelation clean-up handlers while saving cancelability type</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
void pthread_cleanup_push_defer_np(typeof(void (void *)) *routine,
                                   void *arg);
void pthread_cleanup_pop_restore_np(int execute);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_cleanup_push_defer_np(), pthread_cleanup_pop_defer_np():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are the same as <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3) and <b><a href="/docs/linux/man/3-pthread_cleanup_pop/">pthread_cleanup_pop</a></b>(3), except for the differences noted on this page.</p>
<p>Like <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3), <b>pthread_cleanup_push_defer_np</b>() pushes <i>routine</i> onto the thread's stack of cancelation clean-up handlers. In addition, it also saves the thread's current cancelability type, and sets the cancelability type to &quot;deferred&quot; (see <b><a href="/docs/linux/man/3-pthread_setcanceltype/">pthread_setcanceltype</a></b>(3)); this ensures that cancelation clean-up will occur even if the thread's cancelability type was &quot;asynchronous&quot; before the call.</p>
<p>Like <b><a href="/docs/linux/man/3-pthread_cleanup_pop/">pthread_cleanup_pop</a></b>(3), <b>pthread_cleanup_pop_restore_np</b>() pops the top-most clean-up handler from the thread's stack of cancelation clean-up handlers. In addition, it restores the thread's cancelability type to its value at the time of the matching <b>pthread_cleanup_push_defer_np</b>().</p>
<p>The caller must ensure that calls to these functions are paired within the same function, and at the same lexical nesting level. Other restrictions apply, as described in <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3).</p>
<p>This sequence of calls:</p>

<pre>pthread_cleanup_push_defer_np(routine, arg);
pthread_cleanup_pop_restore_np(execute);
</pre><p>is equivalent to (but shorter and more efficient than):</p>

<pre>int oldtype;
pthread_cleanup_push(routine, arg);
pthread_setcanceltype(PTHREAD_CANCEL_DEFERRED, &amp;oldtype);
...
pthread_setcanceltype(oldtype, NULL);
pthread_cleanup_pop(execute);
</pre><h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the names.</p> <h2>HISTORY</h2>
<p>glibc 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3), <b><a href="/docs/linux/man/3-pthread_testcancel/">pthread_testcancel</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
