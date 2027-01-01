---
title: "ares_set_local_dev(3)"
name: "ares_set_local_dev"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_local_dev/"
description: "ares_set_local_dev – Bind to a specific network device when creating sockets."
---

<p>ares_set_local_dev – Bind to a specific network device when creating sockets.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_set_local_dev(ares_channel_t *channel, const char* local_dev_name)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_set_local_dev</b> function causes all future sockets to be bound to this device with SO_BINDTODEVICE. This forces communications to go over a certain interface, which can be useful on multi-homed machines. This option is only supported on Linux, the interface must not be already bound to the socket or the current effective user must have CAP_NET_RAW capability in the current network namespace for the option to work. If SO_BINDTODEVICE is not supported or the setsockopt call fails (probably because of permissions), the error is silently ignored.</p> <h2>SEE ALSO</h2>
<p><b>ares_set_local_ip4</b>(3) <b>ares_set_local_ip6</b>(3) <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7)</p> <h2>NOTES</h2>
<p>This function was added in c-ares 1.7.4</p>
