---
title: "picotool-otp-white-label(1)"
name: "picotool-otp-white-label"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-otp-white-label/"
description: "picotool-otp-white-label – Set the white labelling values in OTP"
---

<p>picotool-otp-white-label – Set the white labelling values in OTP</p> <h2>SYNOPSIS</h2>
<pre><code>picotool otp white-label -s &lt;row&gt; &lt;filename&gt; [device-selection]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>JSON file with white labelling values</dd>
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
