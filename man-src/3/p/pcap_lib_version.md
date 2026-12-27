---
title: "pcap_lib_version(3)"
name: "pcap_lib_version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_lib_version/"
description: "pcap_lib_version – get the version information for libpcap"
---

<p>pcap_lib_version – get the version information for libpcap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
const char *pcap_lib_version(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_lib_version</b>() returns a pointer to a string giving information about the version of the libpcap library being used; note that it contains more information than just a version number.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
