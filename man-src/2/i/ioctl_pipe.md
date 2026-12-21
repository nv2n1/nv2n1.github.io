---
title: "ioctl_pipe(2)"
name: "ioctl_pipe"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_pipe/"
description: "ioctl_pipe – ioctl() operations for general notification mechanism"
---

<p>ioctl_pipe – ioctl() operations for general notification mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/watch_queue.h&gt;  /* Definition of IOC_WATCH_QUEUE_* */
#include &lt;sys/ioctl.h&gt;
int ioctl(int pipefd, IOC_WATCH_QUEUE_SET_SIZE, int size);
int ioctl(int pipefd, IOC_WATCH_QUEUE_SET_FILTER,
          struct watch_notification_filter *filter);</code></pre><h2>DESCRIPTION</h2>
<p>The following <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are provided to set up general notification queue parameters. The notification queue is built on the top of a <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) opened with the <b>O_NOTIFICATION_PIPE</b> flag.</p>
<dl> 
<dt><b>IOC_WATCH_QUEUE_SET_SIZE</b> (since Linux 5.8)</dt> 
<dd>Preallocates the pipe buffer memory so that it can fit <i>size</i> notification messages. Currently, <i>size</i> must be between 1 and 512.</dd> 
<dt><b>IOC_WATCH_QUEUE_SET_FILTER</b> (since Linux 5.8)</dt> 
<dd>Watch queue filter can limit events that are received. Filters are passed in a <i>struct watch_notification_filter</i> and each filter is described by a <i>struct watch_notification_type_filter</i> structure.</dd>
<dd><pre>struct watch_notification_filter {
        __u32   nr_filters;
        __u32   __reserved;
        struct watch_notification_type_filter filters[];
};
struct watch_notification_type_filter {
        __u32   type;
        __u32   info_filter;
        __u32   info_mask;
        __u32   subtype_filter[8];
};
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
