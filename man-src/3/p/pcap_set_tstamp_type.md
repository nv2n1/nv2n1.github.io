---
title: "pcap_set_tstamp_type(3)"
name: "pcap_set_tstamp_type"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_tstamp_type/"
description: "pcap_set_tstamp_type – set the time stamp type to be used by a capture device"
---

<p>pcap_set_tstamp_type – set the time stamp type to be used by a capture device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_tstamp_type(pcap_t *p, int tstamp_type);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_tstamp_type</b>() sets the type of time stamp desired for packets captured on the pcap descriptor to the type specified by <i>tstamp_type</i>. It must be called on a pcap descriptor created by <b>pcap_create</b>(3PCAP) that has not yet been activated by <b>pcap_activate</b>(3PCAP). <b>pcap_list_tstamp_types</b>(3PCAP) will give a list of the time stamp types supported by a given capture device. See <b><a href="/docs/linux/man/7-pcap-tstamp/">pcap-tstamp</a></b>(7) for a list of all the time stamp types.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_tstamp_type</b>() returns <b>0</b> on success if the specified time stamp type is expected to be supported by the capture device, <b>PCAP_WARNING_TSTAMP_TYPE_NOTSUP</b> if the specified time stamp type is not supported by the capture device, <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated, and <b>PCAP_ERROR_CANTSET_TSTAMP_TYPE</b> if the capture device doesn't support setting the time stamp type (only older versions of libpcap will return that; newer versions will always allow the time stamp type to be set to the default type).</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>This function became available in libpcap release 1.2.1. In previous releases, the time stamp type cannot be set; only the default time stamp type offered by a capture source is available.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_tstamp_type_name_to_val</b>(3PCAP)</p>
