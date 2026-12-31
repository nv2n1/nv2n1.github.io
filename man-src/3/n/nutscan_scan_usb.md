---
title: "nutscan_scan_usb(3)"
name: "nutscan_scan_usb"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_scan_usb/"
description: "nutscan_scan_usb – Scan NUT compatible USB devices."
---

<p>nutscan_scan_usb – Scan NUT compatible USB devices.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        nutscan_device_t * nutscan_scan_usb(nutscan_usb_t * scanopts);</code></pre><p>Note</p><p>Before libnutscan version 2.5.0 there was no argument:</p><pre><code>nutscan_device_t * nutscan_scan_usb(void);</code></pre><p>After the API update to have an argument, equivalent default activity can be achieved by passing NULL value for the argument.</p><h2>DESCRIPTION</h2>
<p>The <b>nutscan_scan_usb()</b> function tries to detect NUT compatible USB devices.</p>
<p>The scanopts argument contains toggles about values that would be reported into the generated device section. Currently they regard physical link details which can change over time (e.g. USB re-enumeration due to software or hardware re-connections); see nut-scan.h for current details:</p>
 <pre>/* USB scan options structure */
typedef struct nutscan_usb {
    /* Hardware link related values below are not reliable for run-time
     * matching (they can change over time) but can be useful if e.g.
     * &quot;serial&quot; is not available or unique */
    int report_bus;
    int report_busport;
    int report_device;
    /* The value is not currently used for device matching, but might be
     * used later, and it is available from discovery */
    int report_bcdDevice;
} nutscan_usb_t;</pre> <p>You MUST call <b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3) before using this function.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_scan_usb()</b> function returns a pointer to a nutscan_device_t structure containing all found devices or NULL if an error occurs or no device is found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_eaton_serial/">nutscan_scan_eaton_serial</a></b>(3)</p>
