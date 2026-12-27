---
title: "pcap_minor_version(3)"
name: "pcap_minor_version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_minor_version/"
description: "pcap_major_version, pcap_minor_version – get the version number of a savefile"
---

<p>pcap_major_version, pcap_minor_version – get the version number of a savefile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_major_version(pcap_t *p);
int pcap_minor_version(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>p</i> refers to a ``savefile'', <b>pcap_major_version</b>() returns the major number of the file format of the ``savefile'' and <b>pcap_minor_version</b>() returns the minor number of the file format of the ``savefile''. The version number is stored in the ``savefile''; note that the meaning of its values depends on the type of ``savefile'' (for example, pcap or pcapng).</p>
<p>If <i>p</i> refers to a live capture, the values returned by <b>pcap_major_version</b>() and <b>pcap_minor_version</b>() are not meaningful.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
