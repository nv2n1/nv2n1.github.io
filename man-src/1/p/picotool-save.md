---
title: "picotool-save(1)"
name: "picotool-save"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-save/"
description: "picotool-save – Save the program / memory stored in flash on the device to a file."
---

<p>picotool-save – Save the program / memory stored in flash on the device to a file.</p> <h2>SYNOPSIS</h2>
<p>picotool save [-p] [-v] [--family &lt;family_id&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</p><p>picotool save -a [-v] [--family &lt;family_id&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</p><p>picotool save -r &lt;from&gt; &lt;to&gt; [-v] [--family &lt;family_id&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</p><h2>OPTIONS</h2>
<p>Selection of data to save</p>
<dl> 
<dt><b>-p</b>, <b>--program</b></dt> 
<dd>Save the installed program only. This is the default</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Save all of flash memory</dd> 
<dt><b>-r</b>, <b>--range</b></dt> 
<dd>Save a range of memory. Note that UF2s always store complete 256byte-aligned blocks of 256 bytes, and the range is expandedaccordingly</dd> 
<dt>&lt;<i>from</i>&gt;</dt> 
<dd>The lower address bound in hex</dd> 
<dt>&lt;<i>to</i>&gt;</dt> 
<dd>The upper address bound in hex</dd>
</dl>
<p>Other</p>
<dl> 
<dt><b>-v</b>, <b>--verify</b></dt> 
<dd>Verify the data was saved correctly</dd> 
<dt><b>--family</b></dt> 
<dd>Specify the family ID to save the file as</dd> 
<dt>&lt;<i>family_id</i>&gt;</dt> 
<dd>family ID to save file as</dd>
</dl>
<p>File to save to</p>
<dl> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | elf | bin) explicitly, ignoring fileextension</dd>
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
