---
title: "lsusb(8)"
name: "lsusb"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsusb/"
description: "lsusb – list USB devices"
---

<p>lsusb – list USB devices</p> <h2>SYNOPSIS</h2>
<pre><code>lsusb [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsusb</b> is a utility for displaying information about USB buses in the system and the devices connected to them. It uses udev's hardware database to associate a full human-readable name to the vendor ID and the product ID.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Tells <i>lsusb</i> to be verbose and display detailed information about the devices shown. This includes configuration descriptors for the device's current speed. Class descriptors will be shown, when available, for USB device classes including hub, audio, HID, communications, and chipcard. Can be used with the <b>-t</b> option.</dd> 
<dt><b>-s</b> [[<i>bus</i>]<b>:</b>][<i>devnum</i>]</dt> 
<dd>Show only devices in specified <i>bus</i> and/or <i>devnum</i>. Both IDs are given in decimal and may be omitted.</dd> 
<dt><b>-d</b> [<i>vendor</i>]<b>:</b>[<i>product</i>]</dt> 
<dd>Show only devices with the specified vendor and product ID. Both IDs are given in hexadecimal.</dd> 
<dt><b>-D <i>device</i></b></dt> 
<dd>Do not scan the /dev/bus/usb directory, instead display only information about the device whose device file is given. The device file should be something like /dev/bus/usb/001/001. This option displays detailed information like the <b>-v</b> option; you must be root to do this.</dd> 
<dt><b>-t</b>, <b>--tree</b></dt> 
<dd>Tells <i>lsusb</i> to dump the physical USB device hierarchy as a tree. Verbosity can be increased twice with the <b>-v</b> option.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information on standard output, then exit successfully.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the specified device is not found, a non-zero exit code is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b>usbview</b>(8).</p>
 <h2>AUTHOR</h2>
<p>Thomas Sailer, &lt;sailer@ife.ee.ethz.ch&gt;.</p>
