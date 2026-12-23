---
title: "sigevent(3)"
name: "sigevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigevent/"
description: "sigevent, sigval – structure for notification from asynchronous routines"
---

<p>sigevent, sigval – structure for notification from asynchronous routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
struct sigevent {
    int             sigev_notify;  /* Notification type */
    int             sigev_signo;   /* Signal number */
    union sigval    sigev_value;   /* Data passed with notification */
    typeof(void (union sigval))  *sigev_notify_function;
                                   /* Notification function
                                      (SIGEV_THREAD) */
    pthread_attr_t *sigev_notify_attributes;
                                   /* Notification attributes */
    /* Linux only: */
    pid_t           sigev_notify_thread_id;
                                   /* ID of thread to signal
                                      (SIGEV_THREAD_ID) */
};
union sigval {                     /* Data passed with notification */
    int             sival_int;     /* Integer value */
    void           *sival_ptr;     /* Pointer value */
};</code></pre><h2>DESCRIPTION</h2> <h3>sigevent</h3>
<p>The <i>sigevent</i> structure is used by various APIs to describe the way a process is to be notified about an event (e.g., completion of an asynchronous request, expiration of a timer, or the arrival of a message).</p>
<p>The definition shown in the SYNOPSIS is approximate: some of the fields in the <i>sigevent</i> structure may be defined as part of a union. Programs should employ only those fields relevant to the value specified in <i>sigev_notify</i>.</p>
<p>The <i>sigev_notify</i> field specifies how notification is to be performed. This field can have one of the following values:</p>
<dl> 
<dt><b>SIGEV_NONE</b></dt> 
<dd>A &quot;null&quot; notification: don't do anything when the event occurs.</dd> 
<dt><b>SIGEV_SIGNAL</b></dt> 
<dd>Notify the process by sending the signal specified in <i>sigev_signo</i>.</dd>
<dd>If the signal is caught with a signal handler that was registered using the <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) <b>SA_SIGINFO</b> flag, then the following fields are set in the <i>siginfo_t</i> structure that is passed as the second argument of the handler:</dd></dl> <dl> 
<dt><i>si_code</i></dt> 
<dd>This field is set to a value that depends on the API delivering the notification.</dd> 
<dt><i>si_signo</i></dt> 
<dd>This field is set to the signal number (i.e., the same value as in <i>sigev_signo</i>).</dd> 
<dt><i>si_value</i></dt> 
<dd>This field is set to the value specified in <i>sigev_value</i>.</dd>
<dd>Depending on the API, other fields may also be set in the <i>siginfo_t</i> structure.</dd> 
 
<dd>The same information is also available if the signal is accepted using <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2).</dd></dl>
<dl> 
<dt><b>SIGEV_THREAD</b></dt> 
<dd>Notify the process by invoking <i>sigev_notify_function</i> &quot;as if&quot; it were the start function of a new thread. (Among the implementation possibilities here are that each timer notification could result in the creation of a new thread, or that a single thread is created to receive all notifications.) The function is invoked with <i>sigev_value</i> as its sole argument. If <i>sigev_notify_attributes</i> is not NULL, it should point to a <i>pthread_attr_t</i> structure that defines attributes for the new thread (see <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3)).</dd> 
<dt><b>SIGEV_THREAD_ID</b> (Linux-specific)</dt> 
<dd>Currently used only by POSIX timers; see <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2).</dd>
</dl> <h3>sigval</h3>
<p>Data passed with a signal.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1996.</p>
<p><i>&lt;aio.h&gt;</i> and <i>&lt;time.h&gt;</i> define <i>sigevent</i> since POSIX.1-2008.</p> <h2>NOTES</h2>
<p>The following headers also provide <i>sigevent</i>: <i>&lt;aio.h&gt;</i>, <i>&lt;mqueue.h&gt;</i>, and <i>&lt;time.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/3-getaddrinfo_a/">getaddrinfo_a</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-pthread_sigqueue/">pthread_sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-aiocb/">aiocb</a></b>(3type), <b><a href="/docs/linux/man/3-siginfo_t/">siginfo_t</a></b>(3type)</p>
