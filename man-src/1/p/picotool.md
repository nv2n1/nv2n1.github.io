---
title: "picotool(1)"
name: "picotool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool/"
description: "picotool-picotool – Tool for interacting with RP-series device(s) in BOOTSEL mode, or with an RP-series binary"
---

<p>picotool-picotool – Tool for interacting with RP-series device(s) in BOOTSEL mode, or with an RP-series binary</p> <h2>SYNOPSIS</h2>
<p>picotool info [-b] [-m] [-p] [-d] [--debug] [-l] [-a] [device-selection]</p><p>picotool info [-b] [-m] [-p] [-d] [--debug] [-l] [-a] &lt;filename&gt; [-t &lt;type&gt;]</p><p>picotool config [-s &lt;key&gt; &lt;value&gt;] [-g &lt;group&gt;] [device-selection]</p><p>picotool config [-s &lt;key&gt; &lt;value&gt;] [-g &lt;group&gt;] &lt;filename&gt; [-t &lt;type&gt;]</p><p>picotool load [--ignore-partitions] [--family &lt;family_id&gt;] [-p &lt;partition&gt;] [-n] [-N] [-u] [-v] [-x] &lt;filename&gt; [-t &lt;type&gt;] [-o &lt;offset&gt;] [device-selection]</p><p>picotool link [--quiet] [--verbose] &lt;outfile&gt; [-t &lt;type&gt;] &lt;infile1&gt; [-t &lt;type&gt;] &lt;infile2&gt; [-t &lt;type&gt;] [&lt;infile3&gt;] [-t &lt;type&gt;] [-p &lt;pad&gt;]</p><p>picotool save [-p] [-v] [--family &lt;family_id&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</p><p>picotool save -a [-v] [--family &lt;family_id&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</p><p>picotool save -r &lt;from&gt; &lt;to&gt; [-v] [--family &lt;family_id&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</p><p>picotool erase [-a] [device-selection]</p><p>picotool erase -p &lt;partition&gt; [device-selection]</p><p>picotool erase -r &lt;from&gt; &lt;to&gt; [device-selection]</p><p>picotool verify &lt;filename&gt; [-t &lt;type&gt;] [device-selection] [-r &lt;from&gt; &lt;to&gt;] [-o &lt;offset&gt;] [device-selection]</p><p>picotool reboot [-a] [-u] [-g &lt;partition&gt;] [-c &lt;cpu&gt;] [device-selection]</p><p>picotool otp list|get|set|load|dump|permissions|white-label</p><p>picotool partition info|create</p><p>picotool uf2 info|convert</p><p>picotool version [-s] [&lt;version&gt;]</p><p>picotool coprodis [--quiet] [--verbose] &lt;infile&gt; &lt;outfile&gt;</p><p>picotool help [&lt;cmd&gt;]</p><h2>COMMANDS</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>Display information from the target device(s) or file.Without any arguments, this will display basic information forall connected RP-series devices in BOOTSEL mode</dd> 
<dt><b>config</b></dt> 
<dd>Display or change program configuration settings from the targetdevice(s) or file.</dd> 
<dt><b>load</b></dt> 
<dd>Load the program / memory range stored in a file onto thedevice.</dd> 
<dt><b>link</b></dt> 
<dd>Link multiple binaries into one block loop.</dd> 
<dt><b>save</b></dt> 
<dd>Save the program / memory stored in flash on the device to afile.</dd> 
<dt><b>erase</b></dt> 
<dd>Erase the program / memory stored in flash on the device.</dd> 
<dt><b>verify</b></dt> 
<dd>Check that the device contents match those in the file.</dd> 
<dt><b>reboot</b></dt> 
<dd>Reboot the device</dd> 
<dt><b>otp</b></dt> 
<dd>Commands related to the RP2350 OTP (One-Time-Programmable)Memory</dd> 
<dt><b>partition</b></dt> 
<dd>Commands related to RP2350 Partition Tables</dd> 
<dt><b>uf2</b></dt> 
<dd>Commands related to UF2 creation and status</dd> 
<dt><b>version</b></dt> 
<dd>Display picotool version</dd> 
<dt><b>coprodis</b></dt> 
<dd>Post-process coprocessor instructions in disassembly files.</dd> 
<dt><b>help</b></dt> 
<dd>Show general help or help for a specific command</dd>
</dl>
