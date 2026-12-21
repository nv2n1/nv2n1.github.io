---
title: "pthread_timedjoin_np(3)"
name: "pthread_timedjoin_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_timedjoin_np/"
description: "pthread_tryjoin_np, pthread_timedjoin_np – try to join with a terminated thread"
---

<p>pthread_tryjoin_np, pthread_timedjoin_np – try to join with a terminated thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;pthread.h&gt;
int pthread_tryjoin_np(pthread_t thread, void **retval);
int pthread_timedjoin_np(pthread_t thread, void **retval,
                         const struct timespec *abstime);</code></pre><h2>DESCRIPTION</h2>
<p>These functions operate in the same way as <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), except for the differences described on this page.</p>
<p>The <b>pthread_tryjoin_np</b>() function performs a nonblocking join with the thread <i>thread</i>, returning the exit status of the thread in <i>*retval</i>. If <i>thread</i> has not yet terminated, then instead of blocking, as is done by <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), the call returns an error.</p>
<p>The <b>pthread_timedjoin_np</b>() function performs a join-with-timeout. If <i>thread</i> has not yet terminated, then the call blocks until a maximum time, specified in <i>abstime</i>, measured against the <b>CLOCK_REALTIME</b> clock. If the timeout expires before <i>thread</i> terminates, the call returns an error. The <i>abstime</i> argument is a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure, specifying an absolute time measured since the Epoch (see <b><a href="/docs/linux/man/2-time/">time</a></b>(2)).</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return an error number.</p> <h2>ERRORS</h2>
<p>These functions can fail with the same errors as <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3). <b>pthread_tryjoin_np</b>() can in addition fail with the following error:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd><i>thread</i> had not yet terminated at the time of the call.</dd>
</dl>
<p><b>pthread_timedjoin_np</b>() can in addition fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>abstime</i> value is invalid (<i>tv_sec</i> is less than 0 or <i>tv_nsec</i> is greater than 1e9).</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The call timed out before <i>thread</i> terminated.</dd>
</dl>
<p><b>pthread_timedjoin_np</b>() never returns the error <b>EINTR</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_tryjoin_np (), pthread_timedjoin_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the names.</p> <h2>HISTORY</h2>
<p>glibc 2.3.3.</p> <h2>BUGS</h2>
<p>The <b>pthread_timedjoin_np</b>() function measures time by internally calculating a relative sleep interval that is then measured against the <b>CLOCK_MONOTONIC</b> clock instead of the <b>CLOCK_REALTIME</b> clock. Consequently, the timeout is unaffected by discontinuous changes to the <b>CLOCK_REALTIME</b> clock.</p> <h2>EXAMPLES</h2>
<p>The following code waits to join for up to 5 seconds:</p>

<pre>struct timespec ts;
int s;
...
if (clock_gettime(CLOCK_REALTIME, &amp;ts) == -1) {
    /* Handle error */
}
ts.tv_sec += 5;
s = pthread_timedjoin_np(thread, NULL, &amp;ts);
if (s != 0) {
    /* Handle error */
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3), <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
