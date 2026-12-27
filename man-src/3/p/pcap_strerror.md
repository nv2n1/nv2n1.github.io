---
title: "pcap_strerror(3)"
name: "pcap_strerror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_strerror/"
description: "pcap_strerror – convert an errno value to a string"
---

<p>pcap_strerror – convert an errno value to a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
const char *pcap_strerror(int error);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns an error message string corresponding to <i>error</i>. It uses either <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3) or its thread-safe variant if one is available, which currently is the case in every supported OS.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>This function was not thread-safe in libpcap before 1.8.1 on Windows and in libpcap before 1.10.5 on all other OSes.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
