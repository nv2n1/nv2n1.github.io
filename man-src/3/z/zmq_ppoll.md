---
title: "zmq_ppoll(3)"
name: "zmq_ppoll"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_ppoll/"
description: "zmq_ppoll – input/output multiplexing with signal mask"
---

<p>zmq_ppoll – input/output multiplexing with signal mask</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_ppoll (zmq_pollitem_t *items, int nitems, long timeout, const sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The relationship between <i>zmq_poll()</i> and <i>zmq_ppoll()</i> is analogous to the relationship between <a href="/docs/linux/man/2-poll/">poll</a>(2) and <a href="/docs/linux/man/2-ppoll/">ppoll</a>(2) and between <a href="/docs/linux/man/2-select/">select</a>(2) and <a href="/docs/linux/man/2-pselect/">pselect</a>(2): <i>zmq_ppoll()</i> allows an application to safely wait until either a file descriptor becomes ready or until a signal is caught.</p>
<p>When using <i>zmq_ppoll()</i> with <i>sigmask</i> set to NULL, its behavior is identical to that of <i>zmq_poll()</i>. See <b><a href="/docs/linux/man/3-zmq_poll/">zmq_poll</a></b>(3) for more on this.</p>
<p>To make full use of <i>zmq_ppoll()</i>, a non-NULL pointer to a signal mask must be constructed and passed to <i>sigmask</i>. See <a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a>(2) for more details. When this is done, inside the actual <i>ppoll()</i> (or <i>pselect()</i>, see note below) system call, an atomic operation consisting of three steps is performed: 1. The current signal mask is replaced by the one pointed to by <i>sigmask</i>. 2. The actual <i>poll()</i> call is done. 3. The original signal mask is restored. Because these operations are done atomically, there is no opportunity for race conditions in between the calls changing the signal mask and the poll/select system call. This means that only during this (atomic) call, we can unblock certain signals, so that they can be handled <b>at that time only</b>, not outside of the call. This means that effectively, we extend our poller into a function that not only watches sockets for changes, but also watches the &quot;POSIX signal socket&quot; for incoming signals. At other times, these signals will be blocked, and we will not have to deal with interruptions in system calls at these other times.</p>

<p><br/>
<b>Note</b></p><p>The <i>zmq_ppoll()</i> function may be implemented or emulated using operating system interfaces other than <i>ppoll()</i>, and as such may be subject to the limits of those interfaces in ways not defined in this documentation.</p>
 
<p><br/>
<b>Note</b></p><p>There is no <i>ppoll</i> or <i>pselect</i> on Windows, so <i>zmq_ppoll()</i> is not supported in Windows builds. It is still callable, but its <i>sigmask</i> has void pointer type (because <i>sigset_t</i> is also not available on Windows) and <i>zmq_ppoll()</i> will return with an error (see error section below).</p>
 <h2>THREAD SAFETY</h2>
<p>The <b>zmq_pollitem_t</b> array must only be used by the thread which will/is calling <i>zmq_ppoll</i>.</p>
<p>If a socket is contained in multiple <b>zmq_pollitem_t</b> arrays, each owned by a different thread, the socket itself needs to be thead-safe (Server, Client, ...). Otherwise, behaviour is undefined.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>zmq_ppoll()</i> function shall return the number of <b>zmq_pollitem_t</b> structures with events signaled in <i>revents</i> or 0 if no events have been signaled. Upon failure, <i>zmq_ppoll()</i> shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>ETERM</b></p>
<p>At least one of the members of the <i>items</i> array refers to a <i>socket</i> whose associated 0MQ <i>context</i> was terminated.</p>
<p><b>EFAULT</b></p>
<p>The provided <i>items</i> was not valid (NULL).</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before any events were available.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before any events were available.</p>
<p><b>ENOTSUP</b></p>
<p><i>zmq_ppoll()</i> was not activated in this build.</p> <h2>EXAMPLE</h2>
<p><b>Polling indefinitely for input events on both a 0MQ socket and a standard socket.</b>. See the <i>example section</i> of <b><a href="/docs/linux/man/3-zmq_poll/">zmq_poll</a></b>(3). One only needs to replace the <i>zmq_poll</i> call with <i>zmq_ppoll</i> and add a <i>NULL</i> argument for the <i>sigmask</i> parameter.</p>
<p><b>Handle SIGTERM during zmq_ppoll (and block it otherwise).</b>.</p>
 <pre>// simple global signal handler for SIGTERM
static bool sigterm_received = false;
void handle_sigterm (int signum) {
    sigterm_received = true;
}
// set up signal mask and install handler for SIGTERM
sigset_t sigmask, sigmask_without_sigterm;
sigemptyset(&amp;sigmask);
sigaddset(&amp;sigmask, SIGTERM);
sigprocmask(SIG_BLOCK, &amp;sigmask, &amp;sigmask_without_sigterm);
struct sigaction sa;
memset(&amp;sa, '\0', sizeof(sa));
sa.sa_handler = handle_sigterm;
// poll
zmq_pollitem_t items [1];
// Just one item, which refers to 0MQ socket 'socket' */
items[0].socket = socket;
items[0].events = ZMQ_POLLIN;
// Poll for events indefinitely, but also exit on SIGTERM
int rc = zmq_poll (items, 2, -1, &amp;sigmask_without_sigterm);
if (rc &lt; 0 &amp;&amp; errno == EINTR &amp;&amp; sigterm_received) {
  // do your SIGTERM business
} else {
  // do your non-SIGTERM error handling
}</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_poll/">zmq_poll</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p>
<p>Your operating system documentation for the <i>poll()</i> system call.</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
