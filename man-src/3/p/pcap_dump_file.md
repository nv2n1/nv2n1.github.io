---
title: "pcap_dump_file(3)"
name: "pcap_dump_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_dump_file/"
description: "pcap_dump_file – get the standard I/O stream for a savefile being written"
---

<p>pcap_dump_file – get the standard I/O stream for a savefile being written</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
FILE *pcap_dump_file(pcap_dumper_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_dump_file</b>() returns the standard I/O stream of the ``savefile'' opened by <b>pcap_dump_open</b>(3PCAP).</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
