---
title: "pcap_list_datalinks(3)"
name: "pcap_list_datalinks"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_list_datalinks/"
description: "pcap_list_datalinks, pcap_free_datalinks – get a list of link-layer header types supported by a capture device, and free that list"
---

<p>pcap_list_datalinks, pcap_free_datalinks – get a list of link-layer header types supported by a capture device, and free that list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_list_datalinks(pcap_t *p, int **dlt_buf);
void pcap_free_datalinks(int *dlt_list);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_list_datalinks</b>() is used to get a list of the supported link-layer header types of the interface associated with the pcap descriptor. <b>pcap_list_datalinks</b>() allocates an array to hold the list and sets <i>*dlt_buf</i> to point to that array.</p>
<p>The caller is responsible for freeing the array with <b>pcap_free_datalinks</b>(), which frees the list of link-layer header types pointed to by <i>dlt_list</i>.</p>
<p>It must not be called on a pcap descriptor created by <b>pcap_create</b>(3PCAP) that has not yet been activated by <b>pcap_activate</b>(3PCAP).</p> <h2>RETURN VALUE</h2>
<p><b>pcap_list_datalinks</b>() returns the number of link-layer header types in the array on success, <b>PCAP_ERROR_NOT_ACTIVATED</b> if called on a capture handle that has been created but not activated, and <b>PCAP_ERROR</b> on other errors. If <b>PCAP_ERROR</b> is returned, <b>pcap_geterr</b>(3PCAP) or <b>pcap_perror</b>(3PCAP) may be called with <i>p</i> as an argument to fetch or display the error text.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_datalink_val_to_name</b>(3PCAP), <b><a href="/docs/linux/man/7-pcap-linktype/">pcap-linktype</a></b>(7)</p>
