---
title: "ioctl_eventpoll(2)"
name: "ioctl_eventpoll"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_eventpoll/"
description: "ioctl_eventpoll, EPIOCSPARAMS, EPIOCGPARAMS – ioctl() operations for epoll file descriptors"
---

<p>ioctl_eventpoll, EPIOCSPARAMS, EPIOCGPARAMS – ioctl() operations for epoll file descriptors</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/epoll.h&gt;  /* Definition of EPIOC* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, EPIOCSPARAMS, const struct epoll_params *argp);
int ioctl(int fd, EPIOCGPARAMS, struct epoll_params *argp);
#include &lt;sys/epoll.h&gt;

struct epoll_params {
    uint32_t  busy_poll_usecs;   /* Number of usecs to busy poll */
    uint16_t  busy_poll_budget;  /* Max packets per poll */
    uint8_t   prefer_busy_poll;  /* Boolean preference  */
    /* pad the struct to a multiple of 64bits */
    uint8_t   __pad;             /* Must be zero */
};</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>EPIOCSPARAMS</b></dt> 
<dd>Set the <i>epoll_params</i> structure to configure the operation of epoll. Refer to the structure description below to learn what configuration is supported.</dd> 
<dt><b>EPIOCGPARAMS</b></dt> 
<dd>Get the current <i>epoll_params</i> configuration settings.</dd>
</dl>
<p>All operations documented above must be performed on an epoll file descriptor, which can be obtained with a call to <b><a href="/docs/linux/man/2-epoll_create/">epoll_create</a></b>(2) or <b><a href="/docs/linux/man/2-epoll_create1/">epoll_create1</a></b>(2).</p> <h3>The epoll_params structure</h3>
<p><i>argp.busy_poll_usecs</i> denotes the number of microseconds that the network stack will busy poll. During this time period, the network device will be polled repeatedly for packets. This value cannot exceed <b>INT_MAX</b>.</p>
<p><i>argp.busy_poll_budget</i> denotes the maximum number of packets that the network stack will retrieve on each poll attempt. This value cannot exceed <b>NAPI_POLL_WEIGHT</b> (which is 64 as of Linux 6.9), unless the process is run with <b>CAP_NET_ADMIN</b>.</p>
<p><i>argp.prefer_busy_poll</i> is a boolean field and must be either 0 (disabled) or 1 (enabled). If enabled, this indicates to the network stack that busy poll is the preferred method of processing network data and the network stack should give the application the opportunity to busy poll. Without this option, very busy systems may continue to do network processing via the normal method of IRQs triggering softIRQ and NAPI.</p>
<p><i>argp.__pad</i> must be zero.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The kernel was not compiled with busy poll support.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>argp.__pad</i> is not zero.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>argp.busy_poll_usecs</i> exceeds <b>INT_MAX</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>argp.prefer_busy_poll</i> is not 0 or 1.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The process is being run without <b>CAP_NET_ADMIN</b> and the specified <i>argp.busy_poll_budget</i> exceeds <b>NAPI_POLL_WEIGHT</b>.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>argp</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.9, glibc 2.40.</p> <h2>EXAMPLES</h2>
<pre>/* Code to set the epoll params to enable busy polling */
int epollfd = epoll_create1(0);
struct epoll_params params;
if (epollfd == -1) {
    perror(&quot;epoll_create1&quot;);
    exit(EXIT_FAILURE);
}
memset(&amp;params, 0, sizeof(struct epoll_params));
params.busy_poll_usecs = 25;
params.busy_poll_budget = 8;
params.prefer_busy_poll = 1;
if (ioctl(epollfd, EPIOCSPARAMS, &amp;params) == -1) {
    perror(&quot;ioctl&quot;);
    exit(EXIT_FAILURE);
}
/* Code to show how to retrieve the current settings */
memset(&amp;params, 0, sizeof(struct epoll_params));
if (ioctl(epollfd, EPIOCGPARAMS, &amp;params) == -1) {
    perror(&quot;ioctl&quot;);
    exit(EXIT_FAILURE);
}
/* params struct now contains the current parameters */
fprintf(stderr, &quot;epoll usecs: %lu\n&quot;, params.busy_poll_usecs);
fprintf(stderr, &quot;epoll packet budget: %u\n&quot;, params.busy_poll_budget);
fprintf(stderr, &quot;epoll prefer busy poll: %u\n&quot;, params.prefer_busy_poll);
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-epoll_create/">epoll_create</a></b>(2), <b><a href="/docs/linux/man/2-epoll_create1/">epoll_create1</a></b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>
<p><i>linux.git/Documentation/networking/napi.rst</i></p>
<p><i>linux.git/Documentation/admin-guide/sysctl/net.rst</i></p>
