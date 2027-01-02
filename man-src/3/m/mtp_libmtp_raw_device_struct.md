---
title: "mtp_LIBMTP_raw_device_struct(3)"
name: "mtp_libmtp_raw_device_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_raw_device_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>LIBMTP_device_entry_t device_entry uint32_t bus_location uint8_t devnum</p><h2>Detailed Description</h2>
<p>A data structure to hold a raw MTP device connected to the bus.</p> <h2>Field Documentation</h2> <h3>uint32_t LIBMTP_raw_device_struct::bus_location</h3>
<p>Location of the bus, if device available</p>
<p>Referenced by <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3><b>LIBMTP_device_entry_t</b> LIBMTP_raw_device_struct::device_entry</h3>
<p>The device entry for this raw device</p>
<p>Referenced by <b>configure_usb_device()</b>, <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p> <h3>uint8_t LIBMTP_raw_device_struct::devnum</h3>
<p>Device number on the bus, if device available</p>
<p>Referenced by <b>dump_usbinfo()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Open_Raw_Device_Uncached()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
