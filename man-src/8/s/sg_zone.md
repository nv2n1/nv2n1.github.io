---
title: "sg_zone(8)"
name: "sg_zone"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_zone/"
description: "sg_zone – send a SCSI ZONE modifying command"
---

<p>sg_zone – send a SCSI ZONE modifying command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_zone [--all] [--close] [--count=ZC] [--element=EID] [--finish] [--help] [--open] [--remove] [--sequentialize] [--timeout=SE] [--verbose] [--version] [--zone=ID] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI OPEN ZONE, CLOSE ZONE, FINISH ZONE, REMOVE ELEMENT AND MODIFY ZONES or SEQUENTIALIZE ZONE command to the <i>DEVICE</i>. All but the last two are found in the ZBC standard (INCITS 536-2016). The REMOVE ELEMENT AND MODIFY ZONES command was added in zbc2r07 while the SEQUENTIALIZE ZONE command was added in zbc2r01b.</p>
<p>One and only one of the <i>--open</i>, <i>--close</i>, <i>--finish</i>, <i>--remove</i> and <i>--sequentialize</i> options can be chosen.</p>
<p>The REPORT ZONES, REPORT REALMS and REPORT ZONE DOMAINS commands may be accessed via the sg_rep_zones utility. The ZONE ACTIVATE and ZONE QUERY commands may be accessed via the sg_z_act_query utility. The RESET WRITE POINTER command may be accessed via the sg_reset_wp utility.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>sets the ALL field in the cdb.</dd> 
<dt><b>-c</b>, <b>--close</b></dt> 
<dd>causes the CLOSE ZONE command to be sent to the <i>DEVICE</i>.</dd> 
<dt><b>-C</b>, <b>--count</b>=<i>ZC</i></dt> 
<dd>ZC is placed in the Zone Count field in the cdb of all four commands supported by this utility. ZC should be a value from 0 to 65535 (0xffff) inclusive.</dd> 
<dt><b>-e</b>, <b>--element</b>=<i>EID</i></dt> 
<dd>where <i>EID</i> is an element identifier which is a 32 bit unsigned integer starting at one. This field is used by the REMOVE ELEMENT AND MODIFY ZONES command and its default value is zero (which is invalid). So the user needs to supply a valid element identifier when <i>--remove</i> is used.</dd> 
<dt><b>-f</b>, <b>--finish</b></dt> 
<dd>causes the FINISH ZONE command to be sent to the <i>DEVICE</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-o</b>, <b>--open</b></dt> 
<dd>causes the OPEN ZONE command to be sent to the <i>DEVICE</i>.</dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>causes the REMOVE ELEMENT AND MODIFY ZONES command to be sent to the <i>DEVICE</i>. In practice, <i>--element=EID</i> needs to be also given.</dd> 
<dt><b>-S</b>, <b>--sequentialize</b></dt> 
<dd>causes the SEQUENTIALIZE ZONE command to be sent to the <i>DEVICE</i>.</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>SE</i></dt> 
<dd>where <i>SE</i> is the command timeout in seconds. The default is 60 seconds and if 0 is given, it is mapped to 60. An alternate form is <i>--tmo=SE</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-z</b>, <b>--zone</b>=<i>ID</i></dt> 
<dd>where <i>ID</i> is placed in the cdb's ZONE ID field. A zone id is a zone start logical block address (LBA). The default value is 0. <i>ID</i> is assumed to be in decimal unless prefixed with '0x' or has a trailing 'h' which indicate hexadecimal.</dd>
</dl> <h2>NOTES</h2>
<p>After a REMOVE ELEMENT AND MODIFY ZONES command has completed, the element in question is said to be depopulated and any affected zones are placed in the 'offline' zone condition.</p>
<p>SBC-4 has a similar command to REMOVE ELEMENT AND MODIFY ZONES called REMOVE ELEMENT AND TRUNCATE. The difference is that the latter &quot;changes the association between LBAs and physical blocks&quot; and the former does not change that association. In both cases, depopulated elements that have the 'Restoration Allowed' (RALWD) bit set (see sg_get_elem_status) may be restored with the RESTORE ELEMENTS AND REBUILD command (see sg_rem_rest_elem).</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_zone is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_rem_rest_elem,sg_rep_zones,sg_reset_wp,sg_z_act_query(sg3_utils)</b></p>
