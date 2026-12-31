---
title: "nutscan_get_serial_ports_list(3)"
name: "nutscan_get_serial_ports_list"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_get_serial_ports_list/"
description: "nutscan_get_serial_ports_list – Get a port list name from a range of port."
---

<p>nutscan_get_serial_ports_list – Get a port list name from a range of port.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        char ** nutscan_get_serial_ports_list(const char *ports_range);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_get_serial_ports_list()</b> function returns a null terminated array of strings generated from a port range.</p>
<p>The <i>ports_range</i> may be one of:</p>

<p>•a single character from 0 to 9 or a to z, representing a serial communication port depending on the operating system. For instance:</p>
<p>•0 is converted to /dev/ttyS0 and /dev/ttyUSB0 on Linux;</p>

<p>•1 is converted to COM1 on Windows;</p>

<p>•c is converted to /dev/ttyc on Solaris...</p> 
<p>•a range of character in the form X-Y. For instance</p>
<p>•0-1 will be converted to /dev/ttyS0, /dev/ttyS1, /dev/ttyUSB0 and /dev/ttyUSB1 on Linux;</p>

<p>•1-3 will be converted to COM1, COM2 and COM3 on Windows;</p>

<p>•a-c will be converted to /dev/ttya, /dev/ttyb and /dev/ttyc on Solaris.</p> 
<p>•a single port name (/dev/ttyS5, COM4...).</p>

<p>•a list of port names separated with commas: /dev/ttyS0,/dev/ttyS2,/dev/ttyS4 or COM1,COM3...</p>
<p>The returned array can be used in a call to <b>nutscan_scan_eaton_serial</b> to get the serial-port device on a system.</p> <h2>RETURN VALUE</h2>
<p>The <b>nutscan_get_serial_ports_list()</b> function returns NULL if an error occurred (invalid port range) or a pointer to a NULL-terminated array of strings on success.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-serial.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3), <b>nutscan_scan_xml_http_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_scan_eaton_serial/">nutscan_scan_eaton_serial</a></b>(3), <b>nutscan_display_ups_conf_with_sanity_check</b>(3), <b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3), <b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3)</p>
