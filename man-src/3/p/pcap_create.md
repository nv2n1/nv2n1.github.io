---
title: "pcap_create(3)"
name: "pcap_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_create/"
description: "pcap_create – create a live capture handle"
---

<p>pcap_create – create a live capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
char errbuf[PCAP_ERRBUF_SIZE];
pcap_t *pcap_create(const char *source, char *errbuf);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_create</b>() is used to create a packet capture handle to look at packets on the network. <i>source</i> is a string that specifies the network device to open; on Linux systems with 2.2 or later kernels, a <i>source</i> argument of &quot;any&quot; or <b>NULL</b> can be used to capture packets from all interfaces. <i>errbuf</i> is a buffer large enough to hold at least <b>PCAP_ERRBUF_SIZE</b> chars.</p>
<p>The returned handle must be activated with <b>pcap_activate</b>(3PCAP) before packets can be captured with it; options for the capture, such as promiscuous mode, can be set on the handle before activating it.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_create</b>() returns a <b>pcap_t *</b> on success and <b>NULL</b> on failure. If <b>NULL</b> is returned, <i>errbuf</i> is filled in with an appropriate error message.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
