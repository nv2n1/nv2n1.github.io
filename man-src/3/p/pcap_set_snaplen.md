---
title: "pcap_set_snaplen(3)"
name: "pcap_set_snaplen"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_snaplen/"
description: "pcap_set_snaplen – set the snapshot length for a not-yet-activated capture handle"
---

<p>pcap_set_snaplen – set the snapshot length for a not-yet-activated capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_snaplen(pcap_t *p, int snaplen);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_snaplen</b>() sets the snapshot length to be used on a capture handle when the handle is activated to <i>snaplen</i>.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_snaplen</b>() returns <b>0</b> on success or <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_create</b>(3PCAP), <b>pcap_activate</b>(3PCAP)</p>
