---
title: "rte_epoll_event(3)"
name: "rte_epoll_event"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_epoll_event/"
description: "rte_epoll_event"
---

<p>rte_epoll_event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_epoll.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t status int fd int epfd</p><h2>Detailed Description</h2>
<p>interrupt epoll event obj, taken by epoll_event.ptr</p>
<p>Definition at line <b>41</b> of file <b>rte_epoll.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t status</h3>
<p>OUT: event status</p>
<p>Definition at line <b>42</b> of file <b>rte_epoll.h</b>.</p> <h3>int fd</h3>
<p>OUT: event fd</p>
<p>Definition at line <b>43</b> of file <b>rte_epoll.h</b>.</p> <h3>int epfd</h3>
<p>OUT: epoll instance the ev associated with</p>
<p>Definition at line <b>44</b> of file <b>rte_epoll.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
