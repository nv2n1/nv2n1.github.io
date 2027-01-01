---
title: "ares_set_local_ip6(3)"
name: "ares_set_local_ip6"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_local_ip6/"
description: "ares_set_local_ip6 – Set local IPv6 address outgoing requests."
---

<p>ares_set_local_ip6 – Set local IPv6 address outgoing requests.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_set_local_ip6(ares_channel_t *channel, const unsigned char* local_ip6)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_set_local_ip6</b> function sets the IPv6 address for outbound IPv6 requests. The parameter <i>local_ip6</i> is specified in network byte order. This allows users to specify outbound interfaces when used on multi-homed systems. The <i>local_ip6</i> argument must be 16 bytes in length.</p> <h2>SEE ALSO</h2>
<p><b>ares_set_local_ip4</b>(3)</p> <h2>NOTES</h2>
<p>This function was added in c-ares 1.7.4</p>
