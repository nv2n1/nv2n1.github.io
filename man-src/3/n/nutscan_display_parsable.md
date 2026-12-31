---
title: "nutscan_display_parsable(3)"
name: "nutscan_display_parsable"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_display_parsable/"
description: "nutscan_display_parsable – Display the specified `nutscan_device_t` structure on stdout."
---

<p>nutscan_display_parsable – Display the specified `nutscan_device_t` structure on stdout.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        void nutscan_display_parsable(nutscan_device_t * device);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_display_parsable()</b> function displays all NUT devices in <i>device</i> to stdout. It displays them in a way that can be easily parsed, which is:</p>
 <pre>&lt;driver type&gt;:driver=&quot;&lt;driver name&gt;&quot;,port=&quot;&lt;port type&gt;&quot;[,&lt;optional parameter 1&gt;=&quot;&lt;optional data 1&gt;&quot;,&lt;optional parameter 2&gt;=&quot;&lt;optional data 2&gt;&quot;,...]</pre> 
<p>•&lt;driver type&gt; may be one of USB, SNMP, XML, NUT, IPMI or AVAHI.</p>

<p>•&lt;driver name&gt; is the name of the driver’s binary corresponding to this device.</p>

<p>•&lt;port type&gt; and &lt;optional parameter X&gt; depend on &lt;driver name&gt;, see the corresponding driver’s man page.</p>
<p>Note that this format is for machine consumption, so is not associated with sanity checks that may be used along with display method for the ups.conf file format.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p>
