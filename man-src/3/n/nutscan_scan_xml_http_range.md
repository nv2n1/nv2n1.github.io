---
title: "nutscan_scan_xml_http_range(3)"
name: "nutscan_scan_xml_http_range"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_scan_xml_http_range/"
description: "nutscan_scan_xml_http_range – Scan network for XML/HTTP devices."
---

<p>nutscan_scan_xml_http_range – Scan network for XML/HTTP devices.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        #include &lt;unistd.h&gt; /* useconds_t */
        nutscan_device_t * nutscan_scan_xml_http_range(
                const char * start_ip,
                const char * end_ip,
                useconds_t usec_timeout,
                nutscan_xml_t * sec)
        nutscan_device_t * nutscan_scan_ip_range_xml_http(
                nutscan_ip_range_list_t * irl,
                useconds_t usec_timeout,
                nutscan_xml_t * sec)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_scan_xml_http_range()</b> and <b>nutscan_scan_ip_range_xml_http()</b> functions try to detect NUT compatible XML/HTTP devices.</p>
<p>If <i>start_ip</i> for the former or <i>irl</i> for the latter are NULL, the respective function does this by issuing a broadcast message on all currently configured network interfaces.</p>
<p>Otherwise, the former queries every IP ranging from <i>start_ip</i> to <i>stop_ip</i>, , where <i>startIP</i> is mandatory and <i>stopIP</i> is optional (one <i>startIP</i> address is scanned if <i>stopIP</i> is NULL); while the latter can walk several IP address ranges represented by a nutscan_ip_range_list_t structure.</p>
<p>Those IP arguments may be either IPv4 or IPv6 addresses or host names.</p>
<p>It waits up to <i>usec_timeout</i> microseconds for a response from potential devices.</p>
<p>You MUST call <b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3) before using this function.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_scan_xml_http_range()</b> function returns a pointer to a nutscan_device_t structure containing all found devices or NULL if an error occurs or no device is found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_eaton_serial/">nutscan_scan_eaton_serial</a></b>(3), <b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p>
