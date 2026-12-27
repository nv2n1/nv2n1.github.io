---
title: "pcap_dump_close(3)"
name: "pcap_dump_close"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_dump_close/"
description: "pcap_dump_close – close a savefile being written to"
---

<p>pcap_dump_close – close a savefile being written to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
void pcap_dump_close(pcap_dumper_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_dump_close</b>() closes the ``savefile'' associated with <i>p</i> and deallocates resources. This means that, for example, if <i>p</i> refers to a savefile that was opened with <b>pcap_dump_fopen</b>(), the stream provided to that routine will be closed unless it is <b>stdout</b>.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_dump_open</b>(3PCAP), <b>pcap_dump</b>(3PCAP)</p>
