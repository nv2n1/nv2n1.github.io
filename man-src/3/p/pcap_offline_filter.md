---
title: "pcap_offline_filter(3)"
name: "pcap_offline_filter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_offline_filter/"
description: "pcap_offline_filter – check whether a filter matches a packet"
---

<p>pcap_offline_filter – check whether a filter matches a packet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_offline_filter(const struct bpf_program *fp,
    const struct pcap_pkthdr *h, const u_char *pkt);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_offline_filter</b>() checks whether a filter matches a packet. <i>fp</i> is a pointer to a <i>bpf_program</i> struct, usually the result of a call to <b>pcap_compile</b>(3PCAP). <i>h</i> points to the <i>pcap_pkthdr</i> structure for the packet, and <i>pkt</i> points to the data in the packet.</p>
<p>In the <b>bpf_program</b> structure the <b>bf_insns</b> member is either <b>NULL</b> (which means to reject all packets) or points to an array of one or more <b>struct bpf_insn</b> elements, in which case the <b>bf_len</b> member must be set to the number of elements (this is what <b>pcap_compile</b>() produces).</p>
<p>The filter program must have been compiled for a link-layer header type that matches the packet data; also on Linux the filter must not use BPF extensions, see <b>pcap_compile</b>() for more information.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_offline_filter</b>() returns the return value of the filter program. This will be zero if the packet doesn't match the filter and non-zero if the packet matches the filter.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>In libpcap releases before 1.10.7 this function ignored the provided <b>bf_len</b> value.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
