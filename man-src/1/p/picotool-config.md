---
title: "picotool-config(1)"
name: "picotool-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-config/"
description: "picotool-config – Display or change program configuration settings from the target device(s) or file."
---

<p>picotool-config – Display or change program configuration settings from the target device(s) or file.</p> <h2>SYNOPSIS</h2>
<p>picotool config [-s &lt;key&gt; &lt;value&gt;] [-g &lt;group&gt;] [device-selection]</p><p>picotool config [-s &lt;key&gt; &lt;value&gt;] [-g &lt;group&gt;] &lt;filename&gt; [-t &lt;type&gt;]</p><h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>key</i>&gt;</dt> 
<dd>Variable name</dd> 
<dt>&lt;<i>value</i>&gt;</dt> 
<dd>New value</dd> 
<dt><b>-g</b> &lt;<i>group</i>&gt;</dt> 
<dd>Filter by feature group</dd>
</dl> <h2>TARGET SELECTION</h2>
<p>To target one or more connected RP-series device(s) in BOOTSEL mode (the default)</p>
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
<p>To target a file</p>
<dl> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | elf | bin) explicitly, ignoring fileextension</dd>
</dl>
