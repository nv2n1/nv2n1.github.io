---
title: "picotool-reboot(1)"
name: "picotool-reboot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-reboot/"
description: "picotool-reboot – Reboot the device"
---

<p>picotool-reboot – Reboot the device</p> <h2>SYNOPSIS</h2>
<pre><code>picotool reboot [-a] [-u] [-g &lt;partition&gt;] [-c &lt;cpu&gt;] [device-selection]</code></pre><h2>OPTIONS</h2>
<p>Reboot type</p>
<dl> 
<dt><b>-a</b>, <b>--application</b></dt> 
<dd>Reboot back into the application (this is the default)</dd> 
<dt><b>-u</b>, <b>--usb</b></dt> 
<dd>Reboot back into BOOTSEL mode</dd> 
<dt><b>-g</b> &lt;<i>partition</i>&gt;</dt> 
<dd>Select diagnostic partition</dd> 
<dt><b>-c</b> &lt;<i>cpu</i>&gt;</dt> 
<dd>Select arm | riscv CPU (if possible)</dd>
</dl>
<p>Selecting the device to reboot</p>
<dl> 
<dt><b>--bus</b> &lt;<i>bus</i>&gt;</dt> 
<dd>Filter devices by USB bus number</dd> 
<dt><b>--address</b> &lt;<i>addr</i>&gt;</dt> 
<dd>Filter devices by USB device address</dd> 
<dt><b>--vid</b> &lt;<i>vid</i>&gt;</dt> 
<dd>Filter by vendor id</dd> 
<dt><b>--pid</b> &lt;<i>pid</i>&gt;</dt> 
<dd>Filter by product id</dd> 
<dt><b>--ser</b> &lt;<i>ser</i>&gt;</dt> 
<dd>Filter by serial number</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force a device not in BOOTSEL mode but running compatible code toreset so the command can be executed. After executing the command(unless the command itself is a `reboot') the device will berebooted back to application mode</dd> 
<dt><b>-F</b>, <b>--force-no-reboot</b></dt> 
<dd>Force a device not in BOOTSEL mode but running compatible code toreset so the command can be executed. After executing the command(unless the command itself is a `reboot') the device will be leftconnected and accessible to picotool, but without the USB drivemounted</dd>
</dl>
