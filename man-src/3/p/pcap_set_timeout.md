---
title: "pcap_set_timeout(3)"
name: "pcap_set_timeout"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_timeout/"
description: "pcap_set_timeout – set the packet buffer timeout for a not-yet-activated capture handle"
---

<p>pcap_set_timeout – set the packet buffer timeout for a not-yet-activated capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_timeout(pcap_t *p, int to_ms);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_timeout</b>() sets the packet buffer timeout that will be used on a capture handle when the handle is activated to <i>to_ms</i>, which is in units of milliseconds. (See <b>pcap</b>(3PCAP) for an explanation of the packet buffer timeout.)</p>
<p>The behavior, if the timeout isn't specified, is undefined, as is the behavior if the timeout is set to zero or to a negative value. We recommend always setting the timeout to a non-zero value unless immediate mode is set, in which case the timeout has no effect.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_timeout</b>() returns <b>0</b> on success or <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap_create</b>(3PCAP), <b>pcap_activate</b>(3PCAP), <b>pcap_set_immediate_mode</b>(3PCAP)</p>
