---
title: "pcap_tstamp_type_val_to_description(3)"
name: "pcap_tstamp_type_val_to_description"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_tstamp_type_val_to_description/"
description: "pcap_tstamp_type_val_to_name, pcap_tstamp_type_val_to_description – get a name or description for a time stamp type value"
---

<p>pcap_tstamp_type_val_to_name, pcap_tstamp_type_val_to_description – get a name or description for a time stamp type value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap.h&gt;
const char *pcap_tstamp_type_val_to_name(int tstamp_type);
const char *pcap_tstamp_type_val_to_description(int tstamp_type);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_tstamp_type_val_to_name</b>() translates a time stamp type value to the corresponding time stamp type name. <b>NULL</b> is returned on failure.</p>
<p><b>pcap_tstamp_type_val_to_description</b>() translates a time stamp type value to a short description of that time stamp type. <b>NULL</b> is returned on failure.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>These functions became available in libpcap release 1.2.1.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_tstamp_type_name_to_val</b>(3PCAP)</p>
