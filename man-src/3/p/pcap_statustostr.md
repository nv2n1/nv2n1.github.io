---
title: "pcap_statustostr(3)"
name: "pcap_statustostr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_statustostr/"
description: "pcap_statustostr – convert a PCAP_ERROR_ or PCAP_WARNING_ value to a string"
---

<p>pcap_statustostr – convert a PCAP_ERROR_ or PCAP_WARNING_ value to a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
const char *pcap_statustostr(int error);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_statustostr</b>() converts a <b>PCAP_ERROR_</b> or <b>PCAP_WARNING_</b> value returned by a libpcap routine to an error string.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
