---
title: "nutscan_scan_nut(3)"
name: "nutscan_scan_nut"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_scan_nut/"
description: "nutscan_scan_nut – Scan network for available NUT services."
---

<p>nutscan_scan_nut – Scan network for available NUT services.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        #include &lt;unistd.h&gt; /* useconds_t */
        nutscan_device_t * nutscan_scan_nut(
                const char * startIP,
                const char * stopIP,
                const char * port,
                useconds_t usec_timeout);
        nutscan_device_t * nutscan_scan_ip_range_nut(
                nutscan_ip_range_list_t * irl,
                const char * port,
                useconds_t usec_timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_scan_nut()</b> and <b>nutscan_scan_ip_range_nut()</b> functions try to detect available NUT services and their associated devices. The former issues a NUT request on every IP ranging from <i>startIP</i> to <i>stopIP</i>, where <i>startIP</i> is mandatory and <i>stopIP</i> is optional (one <i>startIP</i> address is scanned if <i>stopIP</i> is NULL); while the latter can walk several IP address ranges represented by a nutscan_ip_range_list_t structure.</p>
<p>Those IP arguments may be either IPv4 or IPv6 addresses or host names.</p>
<p>You MUST call <b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3) before using this function.</p>
<p>A specific <i>port</i> number may be passed, or NULL to use the default NUT port.</p>
<p>This function waits up to <i>usec_timeout</i> microseconds before considering an IP address does not respond to NUT queries.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_scan_nut()</b> function returns a pointer to a nutscan_device_t structure containing all found devices or NULL if an error occurs or no device is found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_eaton_serial/">nutscan_scan_eaton_serial</a></b>(3), <b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p>
