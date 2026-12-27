---
title: "pcap_free_tstamp_types(3)"
name: "pcap_free_tstamp_types"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_free_tstamp_types/"
description: "pcap_list_tstamp_types, pcap_free_tstamp_types – get a list of time stamp types supported by a capture device, and free that list"
---

<p>pcap_list_tstamp_types, pcap_free_tstamp_types – get a list of time stamp types supported by a capture device, and free that list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_list_tstamp_types(pcap_t *p, int **tstamp_typesp);
void pcap_free_tstamp_types(int *tstamp_types);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_list_tstamp_types</b>() is used to get a list of the supported time stamp types of the interface associated with the pcap descriptor. <b>pcap_list_tstamp_types</b>() allocates an array to hold the list and sets <i>*tstamp_typesp</i> to point to the array. See <b><a href="/docs/linux/man/7-pcap-tstamp/">pcap-tstamp</a></b>(7) for a list of all the time stamp types.</p>
<p>The caller is responsible for freeing the array with <b>pcap_free_tstamp_types</b>(), which frees the list pointed to by <i>tstamp_types</i>.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_list_tstamp_types</b>() returns the number of time stamp types in the array on success and <b>PCAP_ERROR</b> on failure. A return value of one means that the only time stamp type supported is the one in the list, which is the capture device's default time stamp type. A return value of zero means that the only time stamp type supported is <b>PCAP_TSTAMP_HOST</b>, which is the capture device's default time stamp type (only older versions of libpcap will return that; newer versions will always return one or more types). If <b>PCAP_ERROR</b> is returned, <b>pcap_geterr</b>(3PCAP) or <b>pcap_perror</b>(3PCAP) may be called with <i>p</i> as an argument to fetch or display the error text.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>These functions became available in libpcap release 1.2.1. In previous releases, the time stamp type cannot be set; only the default time stamp type offered by a capture source is available.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_tstamp_type_val_to_name</b>(3PCAP), <b><a href="/docs/linux/man/7-pcap-tstamp/">pcap-tstamp</a></b>(7)</p>
