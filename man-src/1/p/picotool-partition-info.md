---
title: "picotool-partition-info(1)"
name: "picotool-partition-info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-partition-info/"
description: "picotool-partition-info – Print the device’s partition table."
---

<p>picotool-partition-info – Print the device’s partition table.</p> <h2>SYNOPSIS</h2>
<pre><code>picotool partition info [-m &lt;family_id&gt;] [device-selection]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> &lt;<i>family_id</i>&gt;</dt> 
<dd>family ID (will show target partition for said family)</dd>
</dl>
<p>Target device selection</p>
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
