---
title: "pcap_dump(3)"
name: "pcap_dump"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_dump/"
description: "pcap_dump – write a packet to a capture file"
---

<p>pcap_dump – write a packet to a capture file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
void pcap_dump(u_char *user, struct pcap_pkthdr *h,
    u_char *sp);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_dump</b>() outputs a packet to the ``savefile'' opened with <b>pcap_dump_open</b>(3PCAP). Note that its calling arguments are suitable for use with <b>pcap_dispatch</b>(3PCAP) or <b>pcap_loop</b>(3PCAP). If called directly, the <i>user</i> parameter is of type <b>pcap_dumper_t</b> as returned by <b>pcap_dump_open</b>().</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
