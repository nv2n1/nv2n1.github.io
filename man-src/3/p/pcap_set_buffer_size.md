---
title: "pcap_set_buffer_size(3)"
name: "pcap_set_buffer_size"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_buffer_size/"
description: "pcap_set_buffer_size – set the buffer size for a not-yet-activated capture handle"
---

<p>pcap_set_buffer_size – set the buffer size for a not-yet-activated capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_buffer_size(pcap_t *p, int buffer_size);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_buffer_size</b>() sets the buffer size that will be used on a capture handle when the handle is activated to <i>buffer_size</i>, which is in units of bytes.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_buffer_size</b>() returns <b>0</b> on success or <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_create</b>(3PCAP), <b>pcap_activate</b>(3PCAP)</p>
