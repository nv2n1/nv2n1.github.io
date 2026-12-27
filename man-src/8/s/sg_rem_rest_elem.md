---
title: "sg_rem_rest_elem(8)"
name: "sg_rem_rest_elem"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_rem_rest_elem/"
description: "sg_rem_rest_elem – send SCSI remove or restore element command"
---

<p>sg_rem_rest_elem – send SCSI remove or restore element command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_rem_rest_elem [--capacity=RC] [--element=EID] [--help] [--quick] [--remove] [--restore] [--timeout=SE] [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI REMOVE ELEMENT AND TRUNCATE [RMEAT] or RESTORE ELEMENTS AND REBUILD [RSEAR] command to the <i>DEVICE</i>. Since both these commands have a potentially huge impact on the <i>DEVICE</i> (similar to the FORMAT UNIT command: destroying data and taking a long time to complete fully), they first give the user the chance to reconsider (3 times within 15 seconds) before taking action.</p>
<p>Unlike the FORMAT UNIT command, these commands seem designed to work in the background. So they will return quickly (although sbc5r01.pdf does not state that) and the disk will be placed in a reduced functionality state where only a specified number of commands will be executed (e.g. INQUIRY and REPORT LUNS) until the operation is complete. Other commands will receive sense data with a sense key of NOT READY and an additional sense code of 'Depopulation in progress' (for RMEAT) or 'Depopulation restoration in progress' (for RSEAR).</p>
<p>The REMOVE ELEMENT AND TRUNCATE has a close relative in ZBC-2 called the REMOVE ELEMENT AND MODIFY ZONES [RMEMZ] command. See the sg_zone utility for an implementation of the latter command. <br/> The difference between RMEAT and RMEMZ is that the former &quot;changes the association between LBAs and physical blocks&quot; and the latter does not change that association. Zones affected by the RMEMZ command are placed into the zone condition: &quot;Offline&quot;.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-c</b>, <b>--capacity</b>=<i>RC</i></dt> 
<dd>RC stands for Requested Capacity and is the number of logical blocks the <i>DEVICE</i> should have after the element is removed with the RMEAT command. The default value is 0 which allows the <i>DEVICE</i> to decide what the reduced capacity will be after the element removal. The RSEAR command ignores this value.</dd> 
<dt><b>-e</b>, <b>--element</b>=<i>EID</i></dt> 
<dd>where <i>EID</i> is an element identifier which is a 32 bit unsigned integer starting at one. This field is used by the RMEAT command and ignored otherwise. The default value is zero (which is invalid). So the user needs to supply a valid element identifier when <i>--remove</i> is used.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-q</b>, <b>--quick</b></dt> 
<dd>the default action (i.e. when this option is not given) is to give the user 15 seconds to reconsider doing a remove or restore element operation on the <i>DEVICE</i>. When this option is given that step (i.e. the 15 second warning period) is bypassed.</dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>causes the REMOVE ELEMENT AND TRUNCATE command to be sent to the <i>DEVICE</i>. In practice, <i>--element=EID</i> needs to be also given.</dd> 
<dt><b>-R</b>, <b>--restore</b></dt> 
<dd>causes the RESTORE ELEMENTS AND REBUILD command to be sent to the <i>DEVICE</i>.</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>SE</i></dt> 
<dd>where <i>SE</i> is the command timeout in seconds. The default is 60 seconds and if 0 is given, it is mapped to 60. An alternate long form is <i>--tmo=SE</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>Once an element is removed successfully it is termed as &quot;depopulated&quot;. Depopulated elements that have the 'Restoration Allowed' (RALWD) bit set (see sg_get_elem_status) are candidates for future restoration.</p>
<p>A (storage) element of a rotating hard disk is one side of a platter typically associated with one head. Such hard disks typically have multiple platters with two heads per platter (i.e. one head each side of the platter).</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_rem_rest_elem is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_get_elem_status,sg_zone(sg3_utils)</b></p>
