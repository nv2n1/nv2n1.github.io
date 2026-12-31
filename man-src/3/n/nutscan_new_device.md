---
title: "nutscan_new_device(3)"
name: "nutscan_new_device"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_new_device/"
description: "nutscan_new_device – Create a new nutscan_device_t structure."
---

<p>nutscan_new_device – Create a new nutscan_device_t structure.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        nutscan_device_t * nutscan_new_device(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_new_device()</b> function allocates a new nutscan_device_type_t structure.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_new_device()</b> function returns the newly allocated nutscan_device_type_t structure.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-device.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3) <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3) <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3) <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3)</p>
