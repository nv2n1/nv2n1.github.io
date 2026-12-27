---
title: "sg_reset_wp(8)"
name: "sg_reset_wp"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_reset_wp/"
description: "sg_reset_wp – send SCSI RESET WRITE POINTER command"
---

<p>sg_reset_wp – send SCSI RESET WRITE POINTER command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_reset_wp [--all] [--count=ZC] [--help] [--verbose] [--version] [--zone=ID] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI RESET WRITE POINTER command to the <i>DEVICE</i>. This command is described in ZBC standard (INCITS 536-2016) and the draft ZBC-2 documents at T10 (e.g. zbc2r12.pdf).</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>sets the ALL field in the cdb. This causes a reset write pointer operation of all open zones and full zones. When this option is given then the <i>--zone=ID</i> option is ignored. Either this option or the <i>--zone=ID</i> option is required.</dd> 
<dt><b>-C</b>, <b>--count</b>=<i>ZC</i></dt> 
<dd>ZC is placed in the Zone Count field in the cdb of the RESET WRITE POINTER command supported by this utility. ZC should be a value from 0 to 65535 (0xffff) inclusive. <br/> The action that the <i>DEVICE</i> takes with this option depends on whether the <i>--all</i> option is set. See the RESET WRITE POINTER command description (e.g. section 5.9, table 46 in zbc2r12.pdf).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-z</b>, <b>--zone</b>=<i>ID</i></dt> 
<dd>where <i>ID</i> is placed in the cdb's ZONE ID field. A zone id is a zone start logical block address (LBA). This causes a reset write pointer operation on the zone identified by the ZONE ID field. The default value is 0. Either this option or the <i>--all</i> option is required. <i>ID</i> is assumed to be in decimal unless prefixed with '0x' or has a trailing 'h' which indicate hexadecimal.</dd>
</dl> <h2>NOTES</h2>
<p>The Zones Emptied log parameter in the Zoned Block Device Statistics log page counts the number of times the RESET WRITE POINTER command has been (successfully) invoked.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_reset_wp is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2022 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_rep_zones,sg_zone(sg3_utils)</b></p>
