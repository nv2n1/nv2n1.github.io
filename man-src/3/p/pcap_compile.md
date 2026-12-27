---
title: "pcap_compile(3)"
name: "pcap_compile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_compile/"
description: "pcap_compile – compile a filter expression"
---

<p>pcap_compile – compile a filter expression</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_compile(pcap_t *p, struct bpf_program *fp,
    const char *str, int optimize, bpf_u_int32 netmask);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_compile</b>() is used to compile the string <i>str</i> into a filter program. See <b><a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a></b>(7) for the syntax of that string. <i>fp</i> is a pointer to a <i>bpf_program</i> struct and is filled in by <b>pcap_compile</b>(). <i>optimize</i> controls whether optimization on the resulting code is performed. <i>netmask</i> specifies the IPv4 netmask of the network on which packets are being captured; it is used only when checking for IPv4 broadcast addresses in the filter program. If the netmask of the network on which packets are being captured isn't known to the program, or if packets are being captured on the Linux &quot;any&quot; pseudo-interface that can capture on more than one network, a value of <b>PCAP_NETMASK_UNKNOWN</b> can be supplied; tests for IPv4 broadcast addresses will fail to compile, but all other tests in the filter program will be OK.</p>
<p>NOTE: in libpcap 1.8.0 and later, <b>pcap_compile</b>() can be used in multiple threads within a single process. However, in earlier versions of libpcap, it is <i>not</i> safe to use <b>pcap_compile</b>() in multiple threads in a single process without some form of mutual exclusion allowing only one thread to call it at any given time.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_compile</b>() returns <b>0</b> on success and <b>PCAP_ERROR</b> on failure. If <b>PCAP_ERROR</b> is returned, <b>pcap_geterr</b>(3PCAP) or <b>pcap_perror</b>(3PCAP) may be called with <i>p</i> as an argument to fetch or display the error text.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>The <b>PCAP_NETMASK_UNKNOWN</b> constant became available in libpcap release 1.1.0.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_setfilter</b>(3PCAP), <b>pcap_freecode</b>(3PCAP)</p>
