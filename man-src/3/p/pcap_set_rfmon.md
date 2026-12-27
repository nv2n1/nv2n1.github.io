---
title: "pcap_set_rfmon(3)"
name: "pcap_set_rfmon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_rfmon/"
description: "pcap_set_rfmon – set monitor mode for a not-yet-activated capture handle"
---

<p>pcap_set_rfmon – set monitor mode for a not-yet-activated capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_rfmon(pcap_t *p, int rfmon);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_rfmon</b>() sets whether monitor mode should be set on a capture handle when the handle is activated. If <i>rfmon</i> is non-zero, monitor mode will be set, otherwise it will not be set.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_rfmon</b>() returns <b>0</b> on success or <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_create</b>(3PCAP), <b>pcap_activate</b>(3PCAP), <b>pcap_can_set_rfmon</b>(3PCAP)</p>
