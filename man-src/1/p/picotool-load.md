---
title: "picotool-load(1)"
name: "picotool-load"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-load/"
description: "picotool-load – Load the program / memory range stored in a file onto the device."
---

<p>picotool-load – Load the program / memory range stored in a file onto the device.</p> <h2>SYNOPSIS</h2>
<pre><code>picotool load [--ignore-partitions] [--family &lt;family_id&gt;] [-p &lt;partition&gt;] [-n] [-N] [-u] [-v] [-x] &lt;filename&gt; [-t &lt;type&gt;] [-o &lt;offset&gt;] [device-selection]</code></pre><h2>OPTIONS</h2>
<p>Post load actions</p>
<dl> 
<dt><b>--ignore-partitions</b></dt> 
<dd>When writing flash data, ignore the partition table and write toabsolute space</dd> 
<dt><b>--family</b></dt> 
<dd>Specify the family ID of the file to load</dd> 
<dt>&lt;<i>family_id</i>&gt;</dt> 
<dd>family ID to use for load</dd> 
<dt><b>-p</b>, <b>--partition</b></dt> 
<dd>Specify the partition to load into</dd> 
<dt>&lt;<i>partition</i>&gt;</dt> 
<dd>partition to load into</dd> 
<dt><b>-n</b>, <b>--no-overwrite</b></dt> 
<dd>When writing flash data, do not overwrite an existing program inflash. If picotool cannot determine the size/presence of the programin flash, the command fails</dd> 
<dt><b>-N</b>, <b>--no-overwrite-unsafe</b></dt> 
<dd>When writing flash data, do not overwrite an existing program inflash. If picotool cannot determine the size/presence of the programin flash, the load continues anyway</dd> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>Skip writing flash sectors that already contain identical data</dd> 
<dt><b>-v</b>, <b>--verify</b></dt> 
<dd>Verify the data was written correctly</dd> 
<dt><b>-x</b>, <b>--execute</b></dt> 
<dd>Attempt to execute the downloaded file as a program after the load</dd>
</dl>
<p>File to load from</p>
<dl> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | elf | bin) explicitly, ignoring fileextension</dd>
</dl>
<p>BIN file options</p>
<dl> 
<dt><b>-o</b>, <b>--offset</b></dt> 
<dd>Specify the load address for a BIN file</dd> 
<dt>&lt;<i>offset</i>&gt;</dt> 
<dd>Load offset (memory address; default 0x10000000)</dd>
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
