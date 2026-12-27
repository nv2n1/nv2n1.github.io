---
title: "pcap_set_tstamp_precision(3)"
name: "pcap_set_tstamp_precision"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_tstamp_precision/"
description: "pcap_set_tstamp_precision – set the time stamp precision returned in captures"
---

<p>pcap_set_tstamp_precision – set the time stamp precision returned in captures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_tstamp_precision(pcap_t *p, int tstamp_precision);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_tstamp_precision</b>() sets the precision of the time stamp desired for packets captured on the pcap descriptor to the type specified by <i>tstamp_precision</i>. It must be called on a pcap descriptor created by <b>pcap_create</b>(3PCAP) that has not yet been activated by <b>pcap_activate</b>(3PCAP). Two time stamp precisions are supported, microseconds and nanoseconds. One can use options <b>PCAP_TSTAMP_PRECISION_MICRO</b> and <b>PCAP_TSTAMP_PRECISION_NANO</b> to request desired precision. By default, time stamps are in microseconds.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_tstamp_precision</b>() returns <b>0</b> on success if the specified time stamp precision is expected to be supported by the capture device, <b>PCAP_ERROR_TSTAMP_PRECISION_NOTSUP</b> if the capture device does not support the requested time stamp precision, <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>This function became available in libpcap release 1.5.1. In previous releases, time stamps from a capture device or savefile are always given in seconds and microseconds.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_get_tstamp_precision</b>(3PCAP), <b><a href="/docs/linux/man/7-pcap-tstamp/">pcap-tstamp</a></b>(7)</p>
