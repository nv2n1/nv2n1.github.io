---
title: "pcap_perror(3)"
name: "pcap_perror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_perror/"
description: "pcap_geterr, pcap_perror – get or print libpcap error message text"
---

<p>pcap_geterr, pcap_perror – get or print libpcap error message text</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
char *pcap_geterr(pcap_t *p);
void pcap_perror(pcap_t *p, const char *prefix);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_geterr</b>() returns the error text pertaining to the last pcap library error. <b>NOTE</b>: the pointer it returns will no longer point to a valid error message string after the <b>pcap_t</b> passed to it is closed; you must use or copy the string before closing the <b>pcap_t</b>.</p>
<p><b>pcap_perror</b>() prints the text of the last pcap library error on <b>stderr</b>, prefixed by <i>prefix</i>.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
