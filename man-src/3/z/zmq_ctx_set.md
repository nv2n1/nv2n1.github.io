---
title: "zmq_ctx_set(3)"
name: "zmq_ctx_set"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_ctx_set/"
description: "zmq_ctx_set – set context options"
---

<p>zmq_ctx_set – set context options</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_ctx_set (void *context, int
    option_name, int
    option_value);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_ctx_set()</i> function shall set the option specified by the <i>option_name</i> argument to the value of the <i>option_value</i> argument.</p>
<p>The <i>zmq_ctx_set()</i> function accepts the following options:</p> <h3>ZMQ_BLOCKY: Fix blocky behavior</h3>
<p>By default the context will block, forever, on a zmq_ctx_term call. The assumption behind this behavior is that abrupt termination will cause message loss. Most real applications use some form of handshaking to ensure applications receive termination messages, and then terminate the context with <i>ZMQ_LINGER</i> set to zero on all sockets. This setting is an easier way to get the same result. When <i>ZMQ_BLOCKY</i> is set to false, all new sockets are given a linger timeout of zero. You must still close all sockets before calling zmq_ctx_term.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">true (old behavior)</td> </tr>
</table>
 <h3>ZMQ_IO_THREADS: Set number of I/O threads</h3>
<p>The <i>ZMQ_IO_THREADS</i> argument specifies the size of the 0MQ thread pool to handle I/O operations. If your application is using only the <i>inproc</i> transport for messaging you may set this to zero, otherwise set it to at least one. This option only applies before creating any sockets on the context.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1</td> </tr>
</table>
 <h3>ZMQ_THREAD_SCHED_POLICY: Set scheduling policy for I/O threads</h3>
<p>The <i>ZMQ_THREAD_SCHED_POLICY</i> argument sets the scheduling policy for internal context’s thread pool. This option is not available on windows. Supported values for this option can be found in sched.h file, or at <b>http://man7.org/linux/man-pages/man2/sched_setscheduler.2.html</b>. This option only applies before creating any sockets on the context.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr>
</table>
 <h3>ZMQ_THREAD_PRIORITY: Set scheduling priority for I/O threads</h3>
<p>The <i>ZMQ_THREAD_PRIORITY</i> argument sets scheduling priority for internal context’s thread pool. This option is not available on windows. Supported values for this option depend on chosen scheduling policy. On Linux, when the scheduler policy is SCHED_OTHER, SCHED_IDLE or SCHED_BATCH, the OS scheduler will not use the thread priority but rather the thread &quot;nice value&quot;; in such cases, if <i>ZMQ_THREAD_PRIORITY</i> is set to a strictly positive value, the system call &quot;nice&quot; will be used to set the nice value to -20 (max priority) instead of adjusting the thread priority (which must be zero for those scheduling policies). Details can be found in sched.h file, or at <b>http://man7.org/linux/man-pages/man2/sched_setscheduler.2.html</b>. This option only applies before creating any sockets on the context.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr>
</table>
 <h3>ZMQ_THREAD_AFFINITY_CPU_ADD: Add a CPU to list of affinity for I/O threads</h3>
<p>The <i>ZMQ_THREAD_AFFINITY_CPU_ADD</i> argument adds a specific CPU to the affinity list for the internal context’s thread pool. This option is only supported on Linux. This option only applies before creating any sockets on the context. The default affinity list is empty and means that no explicit CPU-affinity will be set on internal context’s threads.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr>
</table>
 <h3>ZMQ_THREAD_AFFINITY_CPU_REMOVE: Remove a CPU to list of affinity for I/O threads</h3>
<p>The <i>ZMQ_THREAD_AFFINITY_CPU_REMOVE</i> argument removes a specific CPU to the affinity list for the internal context’s thread pool. This option is only supported on Linux. This option only applies before creating any sockets on the context. The default affinity list is empty and means that no explicit CPU-affinity will be set on internal context’s threads.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr>
</table>
 <h3>ZMQ_THREAD_NAME_PREFIX: Set name prefix for I/O threads</h3>
<p>The <i>ZMQ_THREAD_NAME_PREFIX</i> argument sets a numeric prefix to each thread created for the internal context’s thread pool. This option is only supported on Linux. This option is useful to help debugging done via &quot;top -H&quot; or &quot;gdb&quot;; in case multiple processes on the system are using ZeroMQ it is useful to provide through this context option an application-specific prefix to distinguish ZeroMQ background threads that belong to different processes. This option only applies before creating any sockets on the context.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr>
</table>
 <h3>ZMQ_MAX_MSGSZ: Set maximum message size</h3>
<p>The <i>ZMQ_MAX_MSGSZ</i> argument sets the maximum allowed size of a message sent in the context. You can query the maximal allowed value with <b><a href="/docs/linux/man/3-zmq_ctx_get/">zmq_ctx_get</a></b>(3) using the <i>ZMQ_MAX_MSGSZ</i> option.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">INT_MAX</td> </tr> <tr> <td style="vertical-align: top;">Maximum value</td> <td style="vertical-align: top;">INT_MAX</td> </tr>
</table>
 <h3>ZMQ_ZERO_COPY_RECV: Specify message decoding strategy</h3>
<p>The <i>ZMQ_ZERO_COPY_RECV</i> argument specifies whether the message decoder should use a zero copy strategy when receiving messages. The zero copy strategy can lead to increased memory usage in some cases. This option allows you to use the older copying strategy. You can query the value of this option with <b><a href="/docs/linux/man/3-zmq_ctx_get/">zmq_ctx_get</a></b>(3) using the <i>ZMQ_ZERO_COPY_RECV</i> option. NOTE: in DRAFT state, not yet available in stable releases.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1</td> </tr>
</table>
 <h3>ZMQ_MAX_SOCKETS: Set maximum number of sockets</h3>
<p>The <i>ZMQ_MAX_SOCKETS</i> argument sets the maximum number of sockets allowed on the context. You can query the maximal allowed value with <b><a href="/docs/linux/man/3-zmq_ctx_get/">zmq_ctx_get</a></b>(3) using the <i>ZMQ_SOCKET_LIMIT</i> option.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1023</td> </tr>
</table>
 <h3>ZMQ_IPV6: Set IPv6 option</h3>
<p>The <i>ZMQ_IPV6</i> argument sets the IPv6 value for all sockets created in the context from this point onwards. A value of 1 means IPv6 is enabled, while 0 means the socket will use only IPv4. When IPv6 is enabled, a socket will connect to, or accept connections from, both IPv4 and IPv6 hosts.</p>
<table> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_ctx_set()</i> function returns zero if successful. Otherwise it returns -1 and sets <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The requested option <i>option_name</i> is unknown.</p> <h2>EXAMPLE</h2>
<p><b>Setting a limit on the number of sockets</b>.</p>
 <pre>void *context = zmq_ctx_new ();
zmq_ctx_set (context, ZMQ_MAX_SOCKETS, 256);
int max_sockets = zmq_ctx_get (context, ZMQ_MAX_SOCKETS);
assert (max_sockets == 256);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_ctx_get/">zmq_ctx_get</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
