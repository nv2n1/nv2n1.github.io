---
title: "pcap_setfilter(3)"
name: "pcap_setfilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_setfilter/"
description: "pcap_setfilter – set the filter"
---

<p>pcap_setfilter – set the filter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_setfilter(pcap_t *p, struct bpf_program *fp);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_setfilter</b>() is used to specify a filter program. <i>fp</i> is a pointer to a <i>bpf_program</i> struct, usually the result of a call to <b>pcap_compile</b>(3PCAP).</p> <h2>RETURN VALUE</h2>
<p><b>pcap_setfilter</b>() returns <b>0</b> on success, <b>PCAP_ERROR_NOT_ACTIVATED</b> if called on a capture handle that has been created but not activated, or <b>PCAP_ERROR</b> on other errors. If <b>PCAP_ERROR</b> is returned, <b>pcap_geterr</b>(3PCAP) or <b>pcap_perror</b>(3PCAP) may be called with <i>p</i> as an argument to fetch or display the error text.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
