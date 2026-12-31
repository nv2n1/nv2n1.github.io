---
title: "nutscan_scan_ipmi(3)"
name: "nutscan_scan_ipmi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_scan_ipmi/"
description: "nutscan_scan_ipmi – Scan local IPMI devices."
---

<p>nutscan_scan_ipmi – Scan local IPMI devices.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        nutscan_device_t * nutscan_scan_ipmi(
                const char * startIP,
                const char * stopIP,
                nutscan_ipmi_t * sec);
        nutscan_device_t * nutscan_scan_ip_range_ipmi(
                nutscan_ip_range_list_t * irl,
                nutscan_ipmi_t * sec);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_scan_ipmi()</b> and <b>nutscan_scan_ip_range_ipmi()</b> functions try to detect IPMI manageable devices.</p>
<p>If <i>start_ip</i> for the former or <i>irl</i> for the latter are NULL, the respective function searches for a local PSU.</p>
<p>Otherwise, it searches for remote hosts that would serve IPMI protocols, and would try to authenticate using the data in <i>sec</i> structure.</p>
<p>The former issues an IPMI request on every IP ranging from <i>startIP</i> to <i>stopIP</i>, where <i>startIP</i> is mandatory and <i>stopIP</i> is optional (one <i>startIP</i> address is scanned if <i>stopIP</i> is NULL); while the latter can walk several IP address ranges represented by a nutscan_ip_range_list_t structure.</p>
<p>Those IP arguments may be either IPv4 or IPv6 addresses or host names.</p>
<p>You MUST call <b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3) before using this function.</p> <h2>BUGS</h2>
<p>Design or implementation of this function may be incomplete: until recently, this man page stated that it was not implemented yet. Source code is present, although some blocks are commented away or hidden with #if 0.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_scan_ipmi()</b> function is not implemented yet.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p>
