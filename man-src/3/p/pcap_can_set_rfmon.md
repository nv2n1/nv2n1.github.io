---
title: "pcap_can_set_rfmon(3)"
name: "pcap_can_set_rfmon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_can_set_rfmon/"
description: "pcap_can_set_rfmon – check whether monitor mode can be set for a not-yet-activated capture handle"
---

<p>pcap_can_set_rfmon – check whether monitor mode can be set for a not-yet-activated capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_can_set_rfmon(pcap_t *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_can_set_rfmon</b>() checks whether monitor mode could be set on a capture handle when the handle is activated.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_can_set_rfmon</b>() returns <b>0</b> if monitor mode could not be set, <b>1</b> if monitor mode could be set, and a negative value on error. A negative return value indicates what error condition occurred. The possible error values are:</p>
<dl> 
<dt><b>PCAP_ERROR_NO_SUCH_DEVICE</b></dt> 
<dd>The capture source specified when the handle was created doesn't exist.</dd> 
<dt><b>PCAP_ERROR_PERM_DENIED</b></dt> 
<dd>The process doesn't have permission to check whether monitor mode could be supported.</dd> 
<dt><b>PCAP_ERROR_ACTIVATED</b></dt> 
<dd>The capture handle has already been activated.</dd> 
<dt><b>PCAP_ERROR</b></dt> 
<dd>Another error occurred. <b>pcap_geterr</b>(3PCAP) or <b>pcap_perror</b>(3PCAP) may be called with <i>p</i> as an argument to fetch or display a message describing the error.</dd>
</dl>
<p>Additional error codes may be added in the future; a program should check for <b>0</b>, <b>1</b>, and negative, return codes, and treat all negative return codes as errors. <b>pcap_statustostr</b>(3PCAP) can be called, with a warning or error code as an argument, to fetch a message describing the warning or error code.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_create</b>(3PCAP), <b>pcap_activate</b>(3PCAP), <b>pcap_set_rfmon</b>(3PCAP)</p>
