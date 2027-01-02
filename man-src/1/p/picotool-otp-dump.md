---
title: "picotool-otp-dump(1)"
name: "picotool-otp-dump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-otp-dump/"
description: "picotool-otp-dump – Dump entire OTP"
---

<p>picotool-otp-dump – Dump entire OTP</p> <h2>SYNOPSIS</h2>
<p>picotool otp dump [-r] [-e] [-p] [--output &lt;filename&gt;] [device-selection]</p><p>picotool otp dump [-r] [-e] [-p] [--output &lt;filename&gt;] &lt;input&gt; [-t &lt;type&gt;]</p><h2>OPTIONS</h2>
<p>Row/field options</p>
<dl> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Get raw 24-bit values. This is the default</dd> 
<dt><b>-e</b>, <b>--ecc</b></dt> 
<dd>Use error correction</dd> 
<dt><b>-p</b>, <b>--pages</b></dt> 
<dd>Index by page number &amp; row number</dd> 
<dt><b>--output</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Output BIN file to dump to (optional)</dd>
</dl> <h2>TARGET SELECTION</h2>
<p>To dump the contents of a target device</p>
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
<p>To dump the contents of an OTP JSON file</p>
<dl> 
<dt>&lt;<i>input</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (json) explicitly, ignoring file extension</dd>
</dl>
