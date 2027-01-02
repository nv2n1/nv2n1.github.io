---
title: "picotool-otp-permissions(1)"
name: "picotool-otp-permissions"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-otp-permissions/"
description: "picotool-otp-permissions – Set the OTP access permissions"
---

<p>picotool-otp-permissions – Set the OTP access permissions</p> <h2>SYNOPSIS</h2>
<pre><code>picotool otp permissions &lt;filename&gt; [--led &lt;pin&gt;] [--hash] [--sign] &lt;key&gt; [device-selection]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>JSON file to load permissions from</dd> 
<dt><b>--led</b> &lt;<i>pin</i>&gt;</dt> 
<dd>LED Pin to flash; default 25</dd>
</dl>
<p>Signing Configuration</p>
<dl> 
<dt><b>--hash</b></dt> 
<dd>Hash the executable</dd> 
<dt><b>--sign</b></dt> 
<dd>Sign the executable</dd> 
<dt>&lt;<i>key</i>&gt;</dt> 
<dd>Key file (.pem)</dd>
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
