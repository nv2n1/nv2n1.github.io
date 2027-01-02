---
title: "mtp_internals(3)"
name: "mtp_internals"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_internals/"
description: "libmtp – internals"
---

<p>libmtp – internals</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void LIBMTP_Set_Debug (int)
void LIBMTP_Init (void)
int LIBMTP_Get_Supported_Devices_List (LIBMTP_device_entry_t **const, int *const)</code></pre> <h2>Function Documentation</h2> <h3>int LIBMTP_Get_Supported_Devices_List (<b>LIBMTP_device_entry_t</b> **const devices, int *const numdevs)</h3>
<p>Get a list of the supported USB devices.</p>

<p>The developers depend on users of this library to constantly add in to the list of supported devices. What we need is the device name, USB Vendor ID (VID) and USB Product ID (PID). put this into a bug ticket at the project homepage, please. The VID/PID is used to let e.g. udev lift the device to console userspace access when it's plugged in.</p>

<p><b>Parameters</b></p>
<p><i>devices</i> a pointer to a pointer that will hold a device list after the call to this function, if it was successful.
<br/>
<i>numdevs</i> a pointer to an integer that will hold the number of devices in the device list if the call was successful.</p>
<p><b>Returns</b></p>
<p>0 if the list was successful retrieved, any other value means failure.</p> <h3>void LIBMTP_Init (void )</h3>
<p>Initialize the library. You are only supposed to call this one, before using the library for the first time in a program. Never re-initialize libmtp!</p>

<p>The only thing this does at the moment is to initialise the filetype mapping table, as well as load MTPZ data if necessary.</p>
<p>References <b>LIBMTP_Set_Debug()</b>.</p> <h3>void LIBMTP_Set_Debug (int level)</h3>
<p>Set the debug level.</p>

<p>By default, the debug level is set to '0' (disable).</p>
<p>References <b>LIBMTP_debug</b>.</p>
<p>Referenced by <b>LIBMTP_Init()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
