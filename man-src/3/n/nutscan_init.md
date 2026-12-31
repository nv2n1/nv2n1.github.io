---
title: "nutscan_init(3)"
name: "nutscan_init"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_init/"
description: "nutscan_init – Initialize the nutscan library."
---

<p>nutscan_init – Initialize the nutscan library.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        void nutscan_init(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_init()</b> function must be called at least once before using any other function of the nutscan library.</p>
<p>It updates the following global variables which can be used by nutscan library user to know which scan methods are available at run-time.</p>
<p>This depends on further libraries installed on the system:</p>

<p>•nutscan_avail_avahi = 1: AVAHI NUT scan is available</p>

<p>•nutscan_avail_ipmi = 1: IPMI scan is available</p>

<p>•nutscan_avail_nut = 1: &quot;Old&quot; NUT method is available</p>

<p>•nutscan_avail_nut_simulation = 1: NUT simulation devices method is available</p>

<p>•nutscan_avail_snmp = 1: SNMP method is available</p>

<p>•nutscan_avail_usb = 1: USB method is available</p>

<p>•nutscan_avail_xml_http = 1: XML HTTP method is available</p>
<p>Note that if a method is reported as unavailable by those variables, the call to the corresponding nutscan_scan_* function will always return NULL.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-init.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b>nutscan_scan_nut_simulation</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3)</p>
