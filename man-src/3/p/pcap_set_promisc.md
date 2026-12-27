---
title: "pcap_set_promisc(3)"
name: "pcap_set_promisc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_promisc/"
description: "pcap_set_promisc – set promiscuous mode for a not-yet-activated capture handle"
---

<p>pcap_set_promisc – set promiscuous mode for a not-yet-activated capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_promisc(pcap_t *p, int promisc);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_promisc</b>() sets whether promiscuous mode should be set on a capture handle when the handle is activated. If <i>promisc</i> is non-zero, promiscuous mode will be set, otherwise it will not be set.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_promisc</b>() returns <b>0</b> on success or <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_create</b>(3PCAP), <b>pcap_activate</b>(3PCAP)</p>
