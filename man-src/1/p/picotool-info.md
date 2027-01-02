---
title: "picotool-info(1)"
name: "picotool-info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-info/"
description: "picotool-info – Display information from the target device(s) or file. Without any arguments, this will display basic information for all connected RP-series devices in BOOTSEL mode"
---

<p>picotool-info – Display information from the target device(s) or file. Without any arguments, this will display basic information for all connected RP-series devices in BOOTSEL mode</p> <h2>SYNOPSIS</h2>
<p>picotool info [-b] [-m] [-p] [-d] [--debug] [-l] [-a] [device-selection]</p><p>picotool info [-b] [-m] [-p] [-d] [--debug] [-l] [-a] &lt;filename&gt; [-t &lt;type&gt;]</p><h2>OPTIONS</h2>
<p>Information to display</p>
<dl> 
<dt><b>-b</b>, <b>--basic</b></dt> 
<dd>Include basic information. This is the default</dd> 
<dt><b>-m</b>, <b>--metadata</b></dt> 
<dd>Include all metadata blocks</dd> 
<dt><b>-p</b>, <b>--pins</b></dt> 
<dd>Include pin information</dd> 
<dt><b>-d</b>, <b>--device</b></dt> 
<dd>Include device information</dd> 
<dt><b>--debug</b></dt> 
<dd>Include device debug information</dd> 
<dt><b>-l</b>, <b>--build</b></dt> 
<dd>Include build attributes</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Include all information</dd>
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
