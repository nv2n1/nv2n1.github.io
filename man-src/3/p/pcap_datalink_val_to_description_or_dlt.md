---
title: "pcap_datalink_val_to_description_or_dlt(3)"
name: "pcap_datalink_val_to_description_or_dlt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_datalink_val_to_description_or_dlt/"
description: "pcap_datalink_val_to_name, pcap_datalink_val_to_description, pcap_datalink_val_to_description_or_dlt – get a name or description for a link-layer header type value"
---

<p>pcap_datalink_val_to_name, pcap_datalink_val_to_description, pcap_datalink_val_to_description_or_dlt – get a name or description for a link-layer header type value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap.h&gt;
const char *pcap_datalink_val_to_name(int dlt);
const char *pcap_datalink_val_to_description(int dlt);
const char *pcap_datalink_val_to_description_or_dlt(int dlt);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_datalink_val_to_name</b>() translates a link-layer header type value to the corresponding link-layer header type name, which is the <b>DLT_</b> name for the link-layer header type value with the <b>DLT_</b> removed. <b>NULL</b> is returned if the type value does not correspond to a known <b>DLT_</b> value.</p>
<p><b>pcap_datalink_val_to_description</b>() translates a link-layer header type value to a short description of that link-layer header type. <b>NULL</b> is returned if the type value does not correspond to a known <b>DLT_</b> value.</p>
<p><b>pcap_datalink_val_to_description_or_dlt</b>() translates a link-layer header type value to a short description of that link-layer header type just like <b>pcap_datalink_val_to_description</b>(). If the type value does not correspond to a known <b>DLT_</b> value, the string &quot;DLT n&quot; is returned, where n is the value of the dlt argument.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>The <b>pcap_datalink_val_to_description_or_dlt</b>() function first became available in libpcap release 1.9.1. In previous releases, <b>pcap_datalink_val_to_description</b>() would have to be called and, if it returned <b>NULL</b>, a default string would have to be constructed.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
