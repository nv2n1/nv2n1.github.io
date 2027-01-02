---
title: "picotool-erase(1)"
name: "picotool-erase"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-erase/"
description: "picotool-erase – Erase the program / memory stored in flash on the device."
---

<p>picotool-erase – Erase the program / memory stored in flash on the device.</p> <h2>SYNOPSIS</h2>
<p>picotool erase [-a] [device-selection]</p><p>picotool erase -p &lt;partition&gt; [device-selection]</p><p>picotool erase -r &lt;from&gt; &lt;to&gt; [device-selection]</p><h2>OPTIONS</h2>
<p>Selection of data to erase</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Erase all of flash memory. This is the default</dd> 
<dt><b>-p</b>, <b>--partition</b></dt> 
<dd>Erase a partition</dd> 
<dt>&lt;<i>partition</i>&gt;</dt> 
<dd>Partition number to erase</dd> 
<dt><b>-r</b>, <b>--range</b></dt> 
<dd>Erase a range of memory. Note that erases must be 4096 byte-aligned,so the range is expanded accordingly</dd> 
<dt>&lt;<i>from</i>&gt;</dt> 
<dd>The lower address bound in hex</dd> 
<dt>&lt;<i>to</i>&gt;</dt> 
<dd>The upper address bound in hex</dd>
</dl>
<p>Source device selection</p>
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
