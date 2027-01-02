---
title: "mtp_LIBMTP_device_entry_struct(3)"
name: "mtp_libmtp_device_entry_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_device_entry_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>char * vendor uint16_t vendor_id char * product uint16_t product_id uint32_t device_flags</p><h2>Detailed Description</h2>
<p>A data structure to hold MTP device entries.</p> <h2>Field Documentation</h2> <h3>uint32_t LIBMTP_device_entry_struct::device_flags</h3>
<p>Bugs, device specifics etc</p>
<p>Referenced by <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>char* LIBMTP_device_entry_struct::product</h3>
<p>The product name of this device</p>
<p>Referenced by <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Detect_Raw_Devices()</b>.</p> <h3>uint16_t LIBMTP_device_entry_struct::product_id</h3>
<p>Product ID for this device</p>
<p>Referenced by <b>configure_usb_device()</b>, <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Detect_Raw_Devices()</b>.</p> <h3>char* LIBMTP_device_entry_struct::vendor</h3>
<p>The vendor of this device</p>
<p>Referenced by <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Detect_Raw_Devices()</b>.</p> <h3>uint16_t LIBMTP_device_entry_struct::vendor_id</h3>
<p>Vendor ID for this device</p>
<p>Referenced by <b>configure_usb_device()</b>, <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Detect_Raw_Devices()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
