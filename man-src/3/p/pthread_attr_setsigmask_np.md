---
title: "pthread_attr_setsigmask_np(3)"
name: "pthread_attr_setsigmask_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_setsigmask_np/"
description: "pthread_attr_setsigmask_np, pthread_attr_getsigmask_np – set/get signal mask attribute in thread attributes object"
---

<p>pthread_attr_setsigmask_np, pthread_attr_getsigmask_np – set/get signal mask attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;pthread.h&gt;
int pthread_attr_setsigmask_np(pthread_attr_t *attr,
                               const sigset_t *sigmask);
int pthread_attr_getsigmask_np(const pthread_attr_t *attr,
                               sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setsigmask_np</b>() function sets the signal mask attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>*sigmask</i>. If <i>sigmask</i> is specified as NULL, then any existing signal mask attribute in <i>attr</i> is unset.</p>
<p>The <b>pthread_attr_getsigmask_np</b>() function returns the signal mask attribute of the thread attributes object referred to by <i>attr</i> in the buffer pointed to by <i>sigmask</i>. If the signal mask attribute is currently unset, then this function returns the special value <b>PTHREAD_ATTR_NO_SIGMASK_NP</b> as its result.</p> <h2>RETURN VALUE</h2>
<p>The <b>pthread_attr_setsigmask_np</b>() function returns 0 on success, or a nonzero error number on failure.</p>
<p>the <b>pthread_attr_getsigmask_np</b>() function returns either 0 or <b>PTHREAD_ATTR_NO_SIGMASK_NP</b>. When 0 is returned, the signal mask attribute is returned via <i>sigmask</i>. A return value of <b>PTHREAD_ATTR_NO_SIGMASK_NP</b> indicates that the signal mask attribute is not set in <i>attr</i>.</p>
<p>On error, these functions return a positive error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>(<b>pthread_attr_setsigmask_np</b>()) Could not allocate memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setsigmask_np (), pthread_attr_getsigmask_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the names.</p> <h2>HISTORY</h2>
<p>glibc 2.32.</p> <h2>NOTES</h2>
<p>The signal mask attribute determines the signal mask that will be assigned to a thread created using the thread attributes object <i>attr</i>. If this attribute is not set, then a thread created using <i>attr</i> will inherit a copy of the creating thread's signal mask.</p>
<p>For more details on signal masks, see <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2). For a description of a set of macros that can be used to manipulate and inspect signal sets, see <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3).</p>
<p>In the absence of <b>pthread_attr_setsigmask_np</b>() it is possible to create a thread with a desired signal mask as follows:</p>
<dl> 
<dt>•</dt> 
<dd>The creating thread uses <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3) to save its current signal mask and set its mask to block all signals.</dd> 
<dt>•</dt> 
<dd>The new thread is then created using <b>pthread_create</b>(); the new thread will inherit the creating thread's signal mask.</dd> 
<dt>•</dt> 
<dd>The new thread sets its signal mask to the desired value using <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3).</dd> 
<dt>•</dt> 
<dd>The creating thread restores its signal mask to the original value.</dd>
</dl>
<p>Following the above steps, there is no possibility for the new thread to receive a signal before it has adjusted its signal mask to the desired value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
