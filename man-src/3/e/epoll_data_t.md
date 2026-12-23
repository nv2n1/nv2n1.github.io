---
title: "epoll_data_t(3)"
name: "epoll_data_t"
section: "3"
letter: "e"
url: "/docs/linux/man/3-epoll_data_t/"
description: "epoll_event, epoll_data, epoll_data_t – epoll event"
---

<p>epoll_event, epoll_data, epoll_data_t – epoll event</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/epoll.h&gt;
struct epoll_event {
    uint32_t      events;  /* Epoll events */
    epoll_data_t  data;    /* User data variable */
};
union epoll_data {
    void     *ptr;
    int       fd;
    uint32_t  u32;
    uint64_t  u64;
};
typedef union epoll_data  epoll_data_t;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>epoll_event</i> structure specifies data that the kernel should save and return when the corresponding file descriptor becomes ready.</p> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>The Linux kernel headers also provide this type, with a slightly different definition:</p>

<pre>#include &lt;linux/eventpoll.h&gt;
struct epoll_event {
    __poll_t  events;
    __u64     data;
};
</pre><h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2), <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2)</p>
