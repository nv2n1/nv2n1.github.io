---
title: "picotool-verify(1)"
name: "picotool-verify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-verify/"
description: "picotool-verify – Check that the device contents match those in the file."
---

<p>picotool-verify – Check that the device contents match those in the file.</p> <h2>SYNOPSIS</h2>
<pre><code>picotool verify &lt;filename&gt; [-t &lt;type&gt;] [-r &lt;from&gt; &lt;to&gt;] [-o &lt;offset&gt;] [device-selection]</code></pre><h2>OPTIONS</h2>
<p>The file to compare against</p>
<dl> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | elf | bin) explicitly, ignoring fileextension</dd>
</dl>
<p>Address options</p>
<dl> 
<dt><b>-r</b>, <b>--range</b></dt> 
<dd>Compare a sub range of memory only</dd> 
<dt>&lt;<i>from</i>&gt;</dt> 
<dd>The lower address bound in hex</dd> 
<dt>&lt;<i>to</i>&gt;</dt> 
<dd>The upper address bound in hex</dd> 
<dt><b>-o</b>, <b>--offset</b></dt> 
<dd>Specify the load address when comparing with a BIN file</dd> 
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
