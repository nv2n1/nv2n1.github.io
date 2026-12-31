---
title: "nutscan_scan_eaton_serial(3)"
name: "nutscan_scan_eaton_serial"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_scan_eaton_serial/"
description: "nutscan_scan_eaton_serial – Scan serial ports for Eaton devices (XCP, SHUT and Q1)."
---

<p>nutscan_scan_eaton_serial – Scan serial ports for Eaton devices (XCP, SHUT and Q1).</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        nutscan_device_t * nutscan_scan_eaton_serial(const char* ports_list);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_scan_eaton_serial()</b> function tries to detect NUT devices which are compatible with Eaton’s serial device protocols (SHUT, XCP and Q1 (aka blazer or megatec)).</p>
<p><i>ports_list</i> is a NULL-terminated array of pointers to strings containing serial device name (/dev/ttyS0, COM1, /dev/ttya...)</p>
<p>You MUST call <b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3) before using this function.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_scan_eaton_serial()</b> function returns a pointer to a nutscan_device_t structure containing all found devices or NULL if an error occurs or no device is found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_get_serial_ports_list/">nutscan_get_serial_ports_list</a></b>(3)</p>
