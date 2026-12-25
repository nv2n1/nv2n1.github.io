---
title: "IP_LOCAL_PORT_RANGE(2)"
name: "ip_local_port_range"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_local_port_range/"
description: "ip_local_port_range – default local port range"
---

<p>IP_LOCAL_PORT_RANGE – default local port range</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_LOCAL_PORT_RANGE,
               const uint32_t *val, sizeof(uint32_t));
int getsockopt(int sockfd, IPPROTO_IP, IP_LOCAL_PORT_RANGE,
               uint32_t *val, sizeof(uint32_t));</code></pre><h2>DESCRIPTION</h2>
<p>Set or get the per-socket default local port range.</p>
<p>This option can be used to clamp down the global local port range, defined by the <i>/proc/sys/net/ipv4/ip_local_port_range</i> interface, for a given socket.</p>
<p>The option takes an <i>uint32_t</i> value with the high 16 bits set to the upper range bound, and the low 16 bits set to the lower range bound. Range bounds are inclusive. The 16-bit values should be in host byte order.</p>
<p>The lower bound has to be less than the upper bound when both bounds are not zero. Otherwise, setting the option fails with EINVAL.</p>
<p>If either bound is outside of the global local port range, or is zero, then that bound has no effect.</p>
<p>To reset the setting, pass zero as both the upper and the lower bound.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 6.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/5-proc_sys_net_ipv4/">proc_sys_net_ipv4</a></b>(5), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
