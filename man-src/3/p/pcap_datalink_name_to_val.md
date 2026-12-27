---
title: "pcap_datalink_name_to_val(3)"
name: "pcap_datalink_name_to_val"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_datalink_name_to_val/"
description: "pcap_datalink_name_to_val – get the link-layer header type value corresponding to a header type name"
---

<p>pcap_datalink_name_to_val – get the link-layer header type value corresponding to a header type name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_datalink_name_to_val(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_datalink_name_to_val</b>() translates a link-layer header type name, which is a <b>DLT_</b> name with the <b>DLT_</b> removed, to the corresponding link-layer header type value. The translation is case-insensitive.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_datalink_name_to_val</b>() returns the type value on success and <b>PCAP_ERROR</b> if the name is not a known type name.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
