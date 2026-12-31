---
title: "nutscan_add_device_to_device(3)"
name: "nutscan_add_device_to_device"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_add_device_to_device/"
description: "nutscan_add_device_to_device – Concatenate two devices structure."
---

<p>nutscan_add_device_to_device – Concatenate two devices structure.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        nutscan_device_t * nutscan_add_device_to_device(
                nutscan_device_t * first,
                nutscan_device_t * second);</code></pre><h2>DESCRIPTION</h2>
<p>The nutscan_device_t contains the following variables:</p>
 <pre>nutscan_device_type_t   type;
char *          driver;
char *          alt_driver_names;
char *          port;
nutscan_options_t       opt;
struct nutscan_device * prev;
struct nutscan_device * next;</pre> <p>This is a double linked list of device. Each device is described by its type, its driver name, its port and any number of optional data.</p>
<p>The <b>nutscan_add_device_to_device()</b> concatenates <i>first</i> and <i>second</i> devices to a unique device. No new device is created, the two linked lists are simply linked to each other. So <i>first</i> and <i>second</i> devices are likely to be modified by this function.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_add_device_to_device()</b> functions returns a pointer to a device containing both passed devices. Note that it’s not a new device, so it is either <i>first</i> or <i>second</i> which is returned.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-device.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3)</p>
