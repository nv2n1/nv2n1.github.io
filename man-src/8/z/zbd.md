---
title: "zbd(8)"
name: "zbd"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zbd/"
description: "zbd – manage zoned block devices"
---

<p>zbd – manage zoned block devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>zbd command [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>zbd</b> is used to manipulate zones of a zoned block device. Zoned block devies are block devices that support the SCSI Zoned Block Commands (ZBC), ATA Zoned-device ATA Commands (ZAC) or NVMe Zoned NameSpace commands (ZNS). The zones to operate on can be specified using the offset and length options.</p>
<p>The <i>device</i> argument must be the pathname of the target zoned block device.</p>
 <h2>COMMANDS</h2>
<p>By default, all commands will operate from the zone at device offset 0 and operate on all zones. The common options <b>-ofst</b> and <b>-len</b> can be used to modify the operation range of commands.</p>
 <h3>report</h3>
<p>The command <b>zbd report</b> is used to obtain and display the device zone information.</p>
<p>By default, the command will report all zones from the start of the device up to the last zone of the device. Options may be used to modify this behavior, changing the starting zone or the size of the report.</p>
<p><b>Report output</b></p>
<table> <tr> <td>Zone</td> <td>Zone number</td> </tr> <tr> <td>type</td> <td>Type of the zone</td> </tr> <tr> <td>ofst</td> <td>Zone start offset in Bytes</td> </tr> <tr> <td>len</td> <td>Zone length in Bytes</td> </tr> <tr> <td>cap</td> <td>Zone usable capacity in Bytes</td> </tr> <tr> <td>wp</td> <td>Zone write pointer position in Bytes</td> </tr> <tr> <td>cond</td> <td>Zone condition</td> </tr> <tr> <td>non_seq</td> <td>Non-sequential write resources active</td> </tr> <tr> <td>reset</td> <td>Reset write pointer recommended</td> </tr>
</table>
<p><b>Zone types</b></p>
<table> <tr> <td>cnv</td> <td>Conventional</td> </tr> <tr> <td>swr</td> <td>Sequential write required</td> </tr> <tr> <td>swp</td> <td>Sequential write preferred</td> </tr> <tr> <td>???</td> <td>Unknown (should not be reported)</td> </tr>
</table>
<p><b>Zone conditions</b></p>
<table> <tr> <td>nw</td> <td>Not write pointer</td> </tr> <tr> <td>em</td> <td>Empty</td> </tr> <tr> <td>fu</td> <td>Full</td> </tr> <tr> <td>oe</td> <td>Explicitly opened</td> </tr> <tr> <td>oi</td> <td>Implicitly opened</td> </tr> <tr> <td>cl</td> <td>Closed</td> </tr> <tr> <td>ol</td> <td>Offline</td> </tr> <tr> <td>ro</td> <td>Read only</td> </tr> <tr> <td>??</td> <td>Reserved conditions (should not be reported)</td> </tr>
</table>
 <h3>reset</h3>
<p>The command <b>zbd reset</b> is used to reset the write pointer of one or more zones.</p>
 <h3>open</h3>
<p>The command <b>zbd open</b> is used to explicitly open one or more zones.</p>
 <h3>close</h3>
<p>The command <b>zbd close</b> is used to close one or more zones.</p>
 <h3>finish</h3>
<p>The command <b>zbd finish</b> is used to finish (transition to full) one or more zones.</p>
 <h3>dump</h3>
<p>Save the zone information and zone data of a zoned device to files. The files are by default saved in the current working directory. A different output path can be specified using the option <b>-d</b>. The file names are prefixed by default using the device base name. The device zone information is saved in the file <i>&lt;devname&gt;_zone_info.dump</i> and the device zone data is saved in the file <i>&lt;devname&gt;_zone_data.dump</i>. The file name prefix can be changed using the option <b>-f</b>.</p>

<p>The <b>dump</b> command will save the data of all conventional zones and the written data of all sequential zones in the operation range. The options <b>-ofst</b> and <b>-len</b> can be used to limit in size the operation range.</p>

<p>The zone information file always saves zone information for all zones of the device, regardless of the specified operation range. This file can be specified in place of a device name with the <b>report</b> command to inspect its content.</p>
 <h3>restore</h3>
<p>Set a zoned block device zone status and zone data according to the zone information and zoned data saved in files generated using the <b>dump</b> command. The resulting state of the target device will be identical to that of the device used to generate the dump files. The <b>restore</b> command will only operate on the zone range that was used with the <b>dump</b> command. The target zoned block device must be compatible with the zoned block device used as the source for the dump operation. That is, the target device must have the same capacity and zone configuration (zone type, zone size and zone capacity) as the source device.</p>

<p>The path and name prefix of the dump files to use for restoring a device can be changed using the options <b>-d</b> and <b>-f</b>.</p>
 <h2>OPTIONS</h2>
<p>Options applicable to all commands are as follows.</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode (for debug).</dd> 
<dt><b>-i</b></dt> 
<dd>Display device information before executing the command.</dd> 
<dt><b>-ofst </b><i>offset</i></dt> 
<dd>Start offset in Bytes of the first zone to operate on.</dd> 
<dt><b>-len </b><i>length</i></dt> 
<dd>Length in Bytes of the range of zones to operate on.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help text and exit.</dd> 
<dt>Options applicable only to the <b>zbd report</b> command are as follows.</dt> 
 
<dt><b>-csv</b></dt> 
<dd>Output zone information using the comma-separated (csv) format.</dd> 
<dt><b>-n</b></dt> 
<dd>Display the number of zones that are to be reported.</dd> 
<dt><b>-c</b></dt> 
<dd>Display the total capacity of all reported zones. When used with the <b>-n</b> and <b>-csv</b> options, the number of zones is output first.</dd> 
<dt><b>-ro </b><i>filter</i></dt> 
<dd>Sepcify reporting option to filter the zone report. <i>filter</i> can be one of the following. <table> <tr> <td>em</td> <td>Empty zones</td> </tr> <tr> <td>oi</td> <td>Implicitly opened zones</td> </tr> <tr> <td>oe</td> <td>Explicitly opened zones</td> </tr> <tr> <td>cl</td> <td>Closed zones</td> </tr> <tr> <td>fu</td> <td>Full zones</td> </tr> <tr> <td>ro</td> <td>Read only zones</td> </tr> <tr> <td>ol</td> <td>Offline zones</td> </tr> <tr> <td>nw</td> <td>Conventional zones</td> </tr> <tr> <td>ns</td> <td>Non_seq write resource zones</td> </tr> <tr> <td>rw</td> <td>Reset write pointer recommended zones</td> </tr> </table>  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Damien Le Moal &lt;damien.lemoal@wdc.com&gt;</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blkzone/">blkzone</a></b>(8)</p>
 <h2>AVAILABILITY</h2>
<p>The zbd command is part of the libzbd library available from <a href="https://github.com/westerndigitalcorporation/libzbd">https://github.com/westerndigitalcorporation/libzbd</a>.</p>
