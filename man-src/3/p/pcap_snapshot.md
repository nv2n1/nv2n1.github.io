---
title: "pcap_snapshot(3)"
name: "pcap_snapshot"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_snapshot/"
description: "pcap_snapshot – get the snapshot length"
---

<p>pcap_snapshot – get the snapshot length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_snapshot(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_snapshot</b>() returns the snapshot length specified when <b>pcap_set_snaplen</b>(3PCAP) or <b>pcap_open_live</b>(3PCAP) was called, for a live capture, or the snapshot length from the capture file, for a ``savefile''.</p>
<p>It must not be called on a pcap descriptor created by <b>pcap_create</b>(3PCAP) that has not yet been activated by <b>pcap_activate</b>(3PCAP).</p> <h2>RETURN VALUE</h2>
<p><b>pcap_snapshot</b>() returns the snapshot length on success and <b>PCAP_ERROR_NOT_ACTIVATED</b> if called on a capture handle that has been created but not activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
