---
title: "pcap_open_dead_with_tstamp_precision(3)"
name: "pcap_open_dead_with_tstamp_precision"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_open_dead_with_tstamp_precision/"
description: "pcap_open_dead, pcap_open_dead_with_tstamp_precision – open a fake pcap_t for compiling filters or opening a capture for output"
---

<p>pcap_open_dead, pcap_open_dead_with_tstamp_precision – open a fake pcap_t for compiling filters or opening a capture for output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
pcap_t *pcap_open_dead(int linktype, int snaplen);
pcap_t *pcap_open_dead_with_tstamp_precision(int linktype, int snaplen,
    u_int precision);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_open_dead</b>() and <b>pcap_open_dead_with_tstamp_precision</b>() are used for creating a <b>pcap_t</b> structure to use when calling the other functions in libpcap. It is typically used when just using libpcap for compiling BPF code; it can also be used if using <b>pcap_dump_open</b>(3PCAP), <b>pcap_dump</b>(3PCAP), and <b>pcap_dump_close</b>(3PCAP) to write a savefile if there is no <b>pcap_t</b> that supplies the packets to be written.</p>
<p><i>linktype</i> specifies the link-layer type for the <b>pcap_t</b>.</p>
<p><i>snaplen</i> specifies the snapshot length for the <b>pcap_t</b>.</p>
<p>When <b>pcap_open_dead_with_tstamp_precision</b>(), is used to create a <b>pcap_t</b> for use with <b>pcap_dump_open</b>(), <i>precision</i> specifies the time stamp precision for packets; <b>PCAP_TSTAMP_PRECISION_MICRO</b> should be specified if the packets to be written have time stamps in seconds and microseconds, and <b>PCAP_TSTAMP_PRECISION_NANO</b> should be specified if the packets to be written have time stamps in seconds and nanoseconds. Its value does not affect <b>pcap_compile</b>(3PCAP).</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>The <b>pcap_open_dead_with_tstamp_precision</b>() function became available in libpcap release 1.5.1. In previous releases, there was no mechanism to open a savefile for writing with time stamps given in seconds and nanoseconds.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b><a href="/docs/linux/man/7-pcap-linktype/">pcap-linktype</a></b>(7)</p>
