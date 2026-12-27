---
title: "pcap_get_tstamp_precision(3)"
name: "pcap_get_tstamp_precision"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_get_tstamp_precision/"
description: "pcap_get_tstamp_precision – get the time stamp precision returned in captures"
---

<p>pcap_get_tstamp_precision – get the time stamp precision returned in captures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_get_tstamp_precision(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_get_tstamp_precision</b>() returns the precision of the time stamp returned in packet captures on the pcap descriptor.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_get_tstamp_precision</b>() returns <b>PCAP_TSTAMP_PRECISION_MICRO</b> or <b>PCAP_TSTAMP_PRECISION_NANO</b>, which indicates that pcap captures contains time stamps in microseconds or nanoseconds respectively.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>This function became available in libpcap release 1.5.1. In previous releases, time stamps from a capture device or savefile are always given in seconds and microseconds.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_set_tstamp_precision</b>(3PCAP), <b><a href="/docs/linux/man/7-pcap-tstamp/">pcap-tstamp</a></b>(7)</p>
