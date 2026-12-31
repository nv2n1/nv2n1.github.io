---
title: "nutscan_scan_snmp(3)"
name: "nutscan_scan_snmp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_scan_snmp/"
description: "nutscan_scan_snmp – Scan network for SNMP devices."
---

<p>nutscan_scan_snmp – Scan network for SNMP devices.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        #include &lt;unistd.h&gt; /* useconds_t */
        nutscan_device_t * nutscan_scan_snmp(
                const char * start_ip,
                const char * stop_ip,
                useconds_t timeout,
                nutscan_snmp_t * sec);
        nutscan_device_t * nutscan_scan_ip_range_snmp(
                nutscan_ip_range_list_t * irl,
                useconds_t usec_timeout,
                nutscan_snmp_t * sec);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_scan_snmp()</b> and <b>nutscan_scan_ip_range_snmp()</b> functions try to detect NUT compatible SNMP devices. The former tries SNMP queries on every IP ranging from <i>start_ip</i> to <i>stop_ip</i>, where <i>startIP</i> is mandatory and <i>stopIP</i> is optional (one <i>startIP</i> address is scanned if <i>stopIP</i> is NULL); while the latter can walk several IP address ranges represented by a nutscan_ip_range_list_t structure.</p>
<p>Those IP arguments may be either IPv4 or IPv6 addresses or host names.</p>
<p>You MUST call <b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3) before using this function.</p>
<p>This function waits up to <i>timeout</i> microseconds before considering an IP address does not respond to SNMP queries.</p>
<p>A valid nutscan_snmp_t structure must be passed to this function.</p>
<p>The nutscan_snmp_t structure contains the following members which must be filled as described below:</p>
 <pre>char * 'community';
char * 'secLevel';
char * 'secName';
char * 'authPassword';
char * 'privPassword';
char * 'authProtocol';
char * 'privProtocol';</pre> <p>If <i>community</i> is not NULL, SNMP v1 request are sent using this <i>community</i>.</p>
<p>If <i>community</i> is NULL and <i>secLevel</i> is NULL, SNMP v1 is selected and <i>community</i> is set to &quot;public&quot;.</p>
<p>In the other cases, SNMP v3 is used. <i>secLevel</i> may be one of SNMP_SEC_LEVEL_NOAUTH, SNMP_SEC_LEVEL_AUTHNOPRIV or SNMP_SEC_LEVEL_AUTHPRIV. <i>secName</i> is the security name and must be non NULL.</p>
<p>If <i>secLevel</i> is set to SNMP_SEC_LEVEL_AUTHNOPRIV, <i>authPassword</i> must be non NULL.</p>
<p>If <i>secLevel</i> is set to SNMP_SEC_LEVEL_AUTHPRIV, <i>authPassword</i> and <i>privPassword</i> must be non NULL.</p>
<p>If <i>authProtocol</i> is NULL, MD5 protocol is used. Else you can set <i>authProtocol</i> to either &quot;MD5&quot; or &quot;SHA&quot;.</p>
<p>If <i>privProtocol</i> is NULL, DES protocol is used. Else you can set <i>privProtocol</i> to either &quot;AES&quot; or &quot;DES&quot;.</p>
<p><i>peername</i> and <i>handle</i> are used internally and do not need any initialization.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_scan_snmp()</b> function returns a pointer to a nutscan_device_t structure containing all found devices or NULL if an error occurs or no device is found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_eaton_serial/">nutscan_scan_eaton_serial</a></b>(3), <b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p>
