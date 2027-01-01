---
title: "nutscan_add_commented_option_to_device(3)"
name: "nutscan_add_commented_option_to_device"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_add_commented_option_to_device/"
description: "nutscan_add_option_to_device, nutscan_add_commented_option_to_device – Add option data to the specified device."
---

<p>nutscan_add_option_to_device, nutscan_add_commented_option_to_device – Add option data to the specified device.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        /* Add enabled option data to the specified device. */
        void nutscan_add_option_to_device(
                nutscan_device_t * device,
                char * option_name,
                char * value);
        /* Since libnutscan version 2.5.0:
         * Add option data to the specified device with an optional comment tag
         * for options suggested, but not currently enabled for actual use. */
        void nutscan_add_commented_option_to_device(
                nutscan_device_t * device,
                char * option_name,
                char * value,
                char * comment_tag);</code></pre><h2>DESCRIPTION</h2>
<p>The nutscan_device_t contains the following variables:</p>
 <pre>nutscan_device_type_t   type;
char *          driver;
char *          alt_driver_names;
char *          port;
nutscan_options_t       opt;
struct nutscan_device * prev;
struct nutscan_device * next;</pre> <p>This is a double linked list of devices. Each <i>device</i> is described by its type, its driver name, its port and any number of optional data.</p>
<p>The <b>nutscan_add_option_to_device()</b> adds an optional data in the given <i>device</i>. Optional data are made of an <i>option_name</i> and an associated <i>value</i>, and optionally a <i>comment_tag</i>. Copies of the <i>option_name</i>, <i>value</i> and <i>comment_tag</i> are stored in the <i>device</i>, so the caller can safely <b><a href="/docs/linux/man/3-free/">free</a></b>(3) all of the original strings used as arguments.</p>

<p><br/>
<b>Note</b></p><p>A non-NULL value of the <i>comment_tag</i> makes the option not-enabled for current use. Depending on the output format, it may be either completely ignored, or rendered as a comment with this value as a prefix (a zero-length string &quot;\0&quot; may be passed to have no prefix).</p>
 <p>Such options and their values may be further sanity-checked and reported as warnings by <b>nutscan_display_sanity_check()</b> dispatcher and its related methods which implement the logic of particular checks. This is used for example when generating an ups.conf file content suggestions with <b>nutscan_display_ups_conf_with_sanity_check()</b> method.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-device.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b>nutscan_display_sanity_check</b>(3), <b>nutscan_display_sanity_check_serial</b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3)</p>
