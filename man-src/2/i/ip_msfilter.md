---
title: "IP_MSFILTER(2)"
name: "ip_msfilter"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_msfilter/"
description: "ip_msfilter – multicast source filtering"
---

<p>IP_MSFILTER – multicast source filtering</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_MSFILTER,
               const struct ip_msfilter *val,
               sizeof(struct ip_msfilter));
struct ip_msfilter {
    struct in_addr  imsf_multiaddr;  // IP multicast group address
    struct in_addr  imsf_interface;  // IP address of local interface
    uint32_t        imsf_fmode;      // Filter-mode
    uint32_t        imsf_numsrc;     // Number of elements in .imsf_slist
    struct in_addr  imsf_slist[1];   // Array of source addresses
};</code></pre><h2>DESCRIPTION</h2>
<p>This option provides access to the advanced full-state filtering API.</p>
<p>There are two macros, <b>MCAST_INCLUDE</b> and <b>MCAST_EXCLUDE</b>, which can be used to specify the filtering mode.</p>
<p>Additionally, the <b>IP_MSFILTER_SIZE</b>(n) macro exists to determine how much memory is needed to store <i>ip_msfilter</i> structure with <i>n</i> sources in the source list.</p>
<p>For the full description of multicast source filtering refer to RFC 3376.</p> <h2>ERRORS</h2>
<p>See <b>IPRROTO_IP</b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.22, Linux 2.5.68.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
