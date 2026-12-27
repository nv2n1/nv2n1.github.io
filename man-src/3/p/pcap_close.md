---
title: "pcap_close(3)"
name: "pcap_close"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_close/"
description: "pcap_close – close a capture device or savefile"
---

<p>pcap_close – close a capture device or savefile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
void pcap_close(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_close</b>() closes the files associated with <i>p</i> and deallocates resources. This means that, for example, if <i>p</i> refers to a savefile that was opened with <b>pcap_fopen_offline</b>() or <b>pcap_fopen_offline_with_tstamp_precision</b>(), the stream provided to the routine will be closed unless it is <b>stdin</b>.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_open_offline</b>(3PCAP)</p>
