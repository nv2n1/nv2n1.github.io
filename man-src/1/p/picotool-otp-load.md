---
title: "picotool-otp-load(1)"
name: "picotool-otp-load"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-otp-load/"
description: "picotool-otp-load – Load the row range stored in a file into OTP and verify. Data is 2 bytes/row for ECC, 4 bytes/row for raw (MSB is ignored)."
---

<p>picotool-otp-load – Load the row range stored in a file into OTP and verify. Data is 2 bytes/row for ECC, 4 bytes/row for raw (MSB is ignored).</p> <h2>SYNOPSIS</h2>
<pre><code>picotool otp load [-r] [-e] [-s &lt;row&gt;] [-i &lt;filename&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</code></pre><h2>OPTIONS</h2>
<p>Row options</p>
<dl> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Set raw 24-bit values. This is the default for BIN files</dd> 
<dt><b>-e</b>, <b>--ecc</b></dt> 
<dd>Use error correction</dd> 
<dt><b>-s</b> &lt;<i>row</i>&gt;</dt> 
<dd>Start row to load at (note use 0x for hex)</dd> 
<dt><b>-i</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Include extra otp definition</dd>
</dl>
<p>File to load row(s) from</p>
<dl> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (json | bin) explicitly, ignoring file extension</dd>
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
