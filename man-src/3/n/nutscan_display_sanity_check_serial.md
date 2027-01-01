---
title: "nutscan_display_sanity_check_serial(3)"
name: "nutscan_display_sanity_check_serial"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_display_sanity_check_serial/"
description: "nutscan_display_sanity_check_serial – Display sanity check warnings about \"serial\" (serial number/code string) optional values in the specified `nutscan_device_t` structure on stdout."
---

<p>nutscan_display_sanity_check_serial – Display sanity check warnings about &quot;serial&quot; (serial number/code string) optional values in the specified `nutscan_device_t` structure on stdout.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        void nutscan_display_sanity_check_serial(nutscan_device_t * device);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_display_sanity_check_serial()</b> function analyzes &quot;serial&quot; optional field in all NUT devices in <i>device</i>, and in case of duplicate or otherwise seemingly invalid values, prints comments to stdout. It displays them in a way that it can be directly copied into the ups.conf file.</p>
<p>It is called from <b>nutscan_display_ups_conf_with_sanity_check()</b> to provide an aggregate content for ups.conf file in one shot.</p> <h2>SEE ALSO</h2>
<p><b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p>
