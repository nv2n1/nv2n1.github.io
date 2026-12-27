---
title: "pcap_file(3)"
name: "pcap_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_file/"
description: "pcap_file – get the standard I/O stream for a savefile being read"
---

<p>pcap_file – get the standard I/O stream for a savefile being read</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
FILE *pcap_file(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_file</b>() returns the standard I/O stream of the ``savefile'', if a ``savefile'' was opened with <b>pcap_open_offline</b>(3PCAP), or <b>NULL</b>, if a network device was opened with <b>pcap_create</b>(3PCAP) and <b>pcap_activate</b>(3PCAP), or with <b>pcap_open_live</b>(3PCAP).</p>
<p>Note that the Packet Capture library is usually built with large file support, so the standard I/O stream of the ``savefile'' might refer to a file larger than 2 gigabytes; applications that use <b>pcap_file</b>() should, if possible, use calls that support large files on the return value of <b>pcap_file</b>() or the value returned by <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3) when passed the return value of <b>pcap_file</b>().</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
