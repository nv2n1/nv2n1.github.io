---
title: "pcap_tstamp_type_name_to_val(3)"
name: "pcap_tstamp_type_name_to_val"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_tstamp_type_name_to_val/"
description: "pcap_tstamp_type_name_to_val – get the time stamp type value corresponding to a time stamp type name"
---

<p>pcap_tstamp_type_name_to_val – get the time stamp type value corresponding to a time stamp type name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_tstamp_type_name_to_val(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_tstamp_type_name_to_val</b>() translates a time stamp type name to the corresponding time stamp type value. The translation is case-insensitive.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_tstamp_type_name_to_val</b>() returns time stamp type value on success and <b>PCAP_ERROR</b> on failure.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>This function became available in libpcap release 1.2.1.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_tstamp_type_val_to_name</b>(3PCAP)</p>
