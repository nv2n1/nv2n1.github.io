---
title: "pcap_set_datalink(3)"
name: "pcap_set_datalink"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_datalink/"
description: "pcap_set_datalink – set the link-layer header type to be used by a capture device"
---

<p>pcap_set_datalink – set the link-layer header type to be used by a capture device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_datalink(pcap_t *p, int dlt);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_datalink</b>() is used to set the current link-layer header type of the pcap descriptor to the type specified by <i>dlt</i>.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_datalink</b>() returns <b>0</b> on success, <b>PCAP_ERROR_NOT_ACTIVATED</b> if called on a capture handle that has been created but not activated, or <b>PCAP_ERROR</b> on other errors. If <b>PCAP_ERROR</b> is returned, <b>pcap_geterr</b>(3PCAP) or <b>pcap_perror</b>(3PCAP) may be called with <i>p</i> as an argument to fetch or display the error text.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_datalink_name_to_val</b>(3PCAP)</p>
