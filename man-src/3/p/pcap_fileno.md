---
title: "pcap_fileno(3)"
name: "pcap_fileno"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_fileno/"
description: "pcap_fileno – get the file descriptor for a live capture"
---

<p>pcap_fileno – get the file descriptor for a live capture</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_fileno(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>p</i> refers to a network device that was opened for a live capture using a combination of <b>pcap_create</b>(3PCAP) and <b>pcap_activate</b>(3PCAP), or using <b>pcap_open_live</b>(3PCAP), <b>pcap_fileno</b>() returns the file descriptor from which captured packets are read.</p>
<p>If <i>p</i> refers to a ``savefile'' that was opened using functions such as <b>pcap_open_offline</b>(3PCAP) or <b>pcap_fopen_offline</b>(3PCAP), a ``dead'' <b>pcap_t</b> opened using <b>pcap_open_dead</b>(3PCAP), or a <b>pcap_t</b> that was created with <b>pcap_create</b>() but that has not yet been activated with <b>pcap_activate</b>(), it returns <b>PCAP_ERROR</b>.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
