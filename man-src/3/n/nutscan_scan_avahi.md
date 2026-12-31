---
title: "nutscan_scan_avahi(3)"
name: "nutscan_scan_avahi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_scan_avahi/"
description: "nutscan_scan_avahi – Scan network for NUT services via mDNS"
---

<p>nutscan_scan_avahi – Scan network for NUT services via mDNS</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        #include &lt;unistd.h&gt; /* useconds_t */
        nutscan_device_t * nutscan_scan_avahi(useconds_t usec_timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_scan_avahi()</b> function tries to detect the NUT service via mDNS, and its associated devices. It uses the Avahi library to do so.</p>
<p>You MUST call <b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3) before using this function.</p>
<p>This function can query perspective IP addresses using NUT protocol, and in this case it waits up to <i>usec_timeout</i> microseconds before considering an IP address to be unresponsive.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_scan_avahi()</b> function returns a pointer to a nutscan_device_t structure containing all found devices.</p>
<p>It returns NULL if an error occurs, or if no device is found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_eaton_serial/">nutscan_scan_eaton_serial</a></b>(3)</p> <h3>Internet resources:</h3>
<p>http://avahi.org/</p>
