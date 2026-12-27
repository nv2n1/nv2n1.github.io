---
title: "pcap_is_swapped(3)"
name: "pcap_is_swapped"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_is_swapped/"
description: "pcap_is_swapped – find out whether a savefile has the native byte order"
---

<p>pcap_is_swapped – find out whether a savefile has the native byte order</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_is_swapped(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_is_swapped</b>() returns true (<b>1</b>) if <i>p</i> refers to a ``savefile'' that uses a different byte order than the current system. For a live capture, it always returns false (<b>0</b>).</p>
<p>It must not be called on a pcap descriptor created by <b>pcap_create</b>(3PCAP) that has not yet been activated by <b>pcap_activate</b>(3PCAP).</p> <h2>RETURN VALUE</h2>
<p><b>pcap_is_swapped</b>() returns true (<b>1</b>) or false (<b>0</b>) on success and <b>PCAP_ERROR_NOT_ACTIVATED</b> if called on a capture handle that has been created but not activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
