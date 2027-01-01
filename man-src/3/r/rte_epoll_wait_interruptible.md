---
title: "rte_epoll_wait_interruptible(3)"
name: "rte_epoll_wait_interruptible"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_epoll_wait_interruptible/"
description: "rte_epoll.h"
---

<p>rte_epoll.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_epoll_event</p><h3>Macros</h3><pre><code>#define RTE_EPOLL_PER_THREAD -1</code></pre><h3>Functions</h3><pre><code>int rte_epoll_wait (int epfd, struct rte_epoll_event *events, int maxevents, int timeout)
int rte_epoll_wait_interruptible (int epfd, struct rte_epoll_event *events, int maxevents, int timeout)
int rte_epoll_ctl (int epfd, int op, int fd, struct rte_epoll_event *event)</code></pre><h2>Detailed Description</h2>
<p>The rte_epoll provides interfaces functions to add delete events, wait poll for an event.</p>
<p>Definition in file <b>rte_epoll.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_EPOLL_PER_THREAD -1</h3>
<p>to hint using per thread epfd</p>
<p>Definition at line <b>48</b> of file <b>rte_epoll.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_epoll_wait (int epfd, struct <b>rte_epoll_event</b> * events, int maxevents, int timeout)</h3>
<p>It waits for events on the epoll instance. Retries if signal received.</p>

<p><b>Parameters</b></p>
<p><i>epfd</i> Epoll instance fd on which the caller wait for events.
<br/>
<i>events</i> Memory area contains the events that will be available for the caller.
<br/>
<i>maxevents</i> Up to maxevents are returned, must greater than zero.
<br/>
<i>timeout</i> Specifying a timeout of -1 causes a block indefinitely. Specifying a timeout equal to zero cause to return immediately.</p>
<p><b>Returns</b></p> <ul> <li>On success, returns the number of available event.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_epoll_wait_interruptible (int epfd, struct <b>rte_epoll_event</b> * events, int maxevents, int timeout)</h3>
<p>It waits for events on the epoll instance. Does not retry if signal received.</p>

<p><b>Parameters</b></p>
<p><i>epfd</i> Epoll instance fd on which the caller wait for events.
<br/>
<i>events</i> Memory area contains the events that will be available for the caller.
<br/>
<i>maxevents</i> Up to maxevents are returned, must greater than zero.
<br/>
<i>timeout</i> Specifying a timeout of -1 causes a block indefinitely. Specifying a timeout equal to zero cause to return immediately.</p>
<p><b>Returns</b></p> <ul> <li>On success, returns the number of available event.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_epoll_ctl (int epfd, int op, int fd, struct <b>rte_epoll_event</b> * event)</h3>
<p>It performs control operations on epoll instance referred by the epfd. It requests that the operation op be performed for the target fd.</p>

<p><b>Parameters</b></p>
<p><i>epfd</i> Epoll instance fd on which the caller perform control operations.
<br/>
<i>op</i> The operation be performed for the target fd.
<br/>
<i>fd</i> The target fd on which the control ops perform.
<br/>
<i>event</i> Describes the object linked to the fd. Note: The caller must take care the object deletion after CTL_DEL.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative errno value, e.g. -EEXIST if the fd is already registered on the epoll instance (a fd shared between vectors).</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
