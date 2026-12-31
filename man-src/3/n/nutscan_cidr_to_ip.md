---
title: "nutscan_cidr_to_ip(3)"
name: "nutscan_cidr_to_ip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_cidr_to_ip/"
description: "nutscan_cidr_to_ip – Convert a CIDR IP to a range of IP address."
---

<p>nutscan_cidr_to_ip – Convert a CIDR IP to a range of IP address.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        int nutscan_cidr_to_ip(const char * cidr, char ** start_ip, char ** stop_ip);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_cidr_to_ip()</b> function converts a range of IP address in the CIDR format given as a string in <i>cidr</i>, to two IPs in strings pointed by <i>start_ip</i> and <i>stop_ip</i> which can be used as input parameters in the scanning functions of the libnutscan API.</p>
<p>It is the caller’s responsibility to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the <i>start_ip</i> and <i>stop_ip</i> strings.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_cidr_to_ip()</b> function returns <i>0</i> if an error occurred (invalid <i>cidr</i> address) or <i>1</i> if successful.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-ip.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3)</p>
