---
title: "pcap_dump_flush(3)"
name: "pcap_dump_flush"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_dump_flush/"
description: "pcap_dump_flush – flush to a savefile packets dumped"
---

<p>pcap_dump_flush – flush to a savefile packets dumped</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_dump_flush(pcap_dumper_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_dump_flush</b>() flushes the output buffer to the ``savefile'', so that any packets written with <b>pcap_dump</b>(3PCAP) but not yet written to the ``savefile'' will be written.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_dump_flush</b>() returns <b>0</b> on success and <b>PCAP_ERROR</b> on failure.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_dump_open</b>(3PCAP)</p>
