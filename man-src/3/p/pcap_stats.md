---
title: "pcap_stats(3)"
name: "pcap_stats"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_stats/"
description: "pcap_stats – get capture statistics"
---

<p>pcap_stats – get capture statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_stats(pcap_t *p, struct pcap_stat *ps);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_stats</b>() fills in the <b>struct pcap_stat</b> pointed to by its second argument. The values represent packet statistics from the start of the run to the time of the call.</p>
<p><b>pcap_stats</b>() is supported only on live captures, not on ``savefiles''; no statistics are stored in ``savefiles'', so no statistics are available when reading from a ``savefile''.</p>
<p>A <b>struct pcap_stat</b> has the following members:</p> <dl> 
<dt><b>ps_recv</b></dt> 
<dd>number of packets received;</dd> 
<dt><b>ps_drop</b></dt> 
<dd>number of packets dropped because there was no room in the operating system's buffer when they arrived, because packets weren't being read fast enough;</dd> 
<dt><b>ps_ifdrop</b></dt> 
<dd>number of packets dropped by the network interface or its driver.</dd>
</dl> <p>The statistics do not behave the same way on all platforms. <b>ps_recv</b> might count packets whether they passed any filter set with <b>pcap_setfilter</b>(3PCAP) or not, or it might count only packets that pass the filter. It also might, or might not, count packets dropped because there was no room in the operating system's buffer when they arrived. <b>ps_drop</b> is not available on all platforms; it is zero on platforms where it's not available. If packet filtering is done in libpcap, rather than in the operating system, it would count packets that don't pass the filter. Both <b>ps_recv</b> and <b>ps_drop</b> might, or might not, count packets not yet read from the operating system and thus not yet seen by the application. <b>ps_ifdrop</b> might, or might not, be implemented; if it's zero, that might mean that no packets were dropped by the interface, or it might mean that the statistic is unavailable, so it should not be treated as an indication that the interface did not drop any packets.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_stats</b>() returns <b>0</b> on success, <b>PCAP_ERROR_NOT_ACTIVATED</b> if called on a capture handle that has been created but not activated, or <b>PCAP_ERROR</b> if there is another error or if <i>p</i> doesn't support packet statistics. If <b>PCAP_ERROR</b> is returned, <b>pcap_geterr</b>(3PCAP) or <b>pcap_perror</b>(3PCAP) may be called with <i>p</i> as an argument to fetch or display the error text.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
