---
title: "nutscan(3)"
name: "nutscan"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan/"
description: "nutscan – Network UPS Tools (NUT) device discovery library"
---

<p>nutscan – Network UPS Tools (NUT) device discovery library</p> <h2>DESCRIPTION</h2>
<p>The Network UPS Tools (NUT) <b>nutscan</b> library provides the same discovery related features that are also offered by <b><a href="/docs/linux/man/8-nut-scanner/">nut-scanner</a></b>(8).</p>
<p>It enables the discovery of supported NUT devices (USB, SNMP, Eaton XML/HTTP and IPMI) and NUT servers (either using Avahi, or the classic connection method).</p> <h2>DISCOVERY FUNCTIONS</h2>
<p>First, include the required header file:</p>
 <pre>#include &lt;nut-scan.h&gt;</pre> <p>Then, to discover new devices, use the appropriate function:</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3) for supported USB devices,</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3) for supported SNMP agents,</p>

<p>•<b>nutscan_scan_xml_http_range</b>(3) for Eaton Network Management Card,</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3) for NUT servers (upsd), using the classic method (search for port),</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3) for NUT servers (upsd), using the mDNS (Avahi) method,</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3) for supported IPMI PSU.</p>
<p>All of these functions return a list of devices found, using the nutscan_device_t structure. This structure is described in <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3).</p>
<p>Helper functions are also provided to output data using standard formats:</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3) for parsable output,</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3) for ups.conf style,</p>

<p>•<b>nutscan_display_ups_conf_with_sanity_check</b>(3) for ups.conf style with comments for warnings about possible configuration problems (if any).</p> <h2>ERROR HANDLING</h2>
<p>There is currently no specific mechanism for error handling.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nut-scanner/">nut-scanner</a></b>(8), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p> <h3>Internet resources:</h3>
<p>http://avahi.org/</p>
