---
title: "pcap_datalink(3)"
name: "pcap_datalink"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_datalink/"
description: "pcap_datalink – get the link-layer header type"
---

<p>pcap_datalink – get the link-layer header type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_datalink(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_datalink</b>() returns the link-layer header type for the live capture or ``savefile'' specified by <i>p</i>.</p>
<p>It must not be called on a pcap descriptor created by <b>pcap_create</b>(3PCAP) that has not yet been activated by <b>pcap_activate</b>(3PCAP).</p>
<p><i>https://www.tcpdump.org/linktypes.html</i> lists the values <b>pcap_datalink</b>() can return and describes the packet formats that correspond to those values.</p>
<p>Do <b>NOT</b> assume that the packets for a given capture or ``savefile`` will have any given link-layer header type, such as <b>DLT_EN10MB</b> for Ethernet. For example, the &quot;any&quot; device on Linux will have a link-layer header type of <b>DLT_LINUX_SLL</b> or <b>DLT_LINUX_SLL2</b> even if all devices on the system at the time the &quot;any&quot; device is opened have some other data link type, such as <b>DLT_EN10MB</b> for Ethernet.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_datalink</b>() returns the link-layer header type on success and <b>PCAP_ERROR_NOT_ACTIVATED</b> if called on a capture handle that has been created but not activated.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b><a href="/docs/linux/man/7-pcap-linktype/">pcap-linktype</a></b>(7)</p>
