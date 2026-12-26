---
title: "scsi_ready(8)"
name: "scsi_ready"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi_ready/"
description: "scsi_ready – do SCSI TEST UNIT READY on devices"
---

<p>scsi_ready – do SCSI TEST UNIT READY on devices</p> <h2>SYNOPSIS</h2>
<pre><code>scsi_ready [--brief] [--help]
    [--verbose] DEVICE [DEVICE]*</code></pre><h2>DESCRIPTION</h2>
<p>This bash shell script calls the sg_turs utility on each given <i>DEVICE</i>. This will send a SCSI TEST UNIT READY command to each <i>DEVICE</i>. Disks, tape drives and DVD/BD players amongst others may respond to this SCSI command.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>for each <i>DEVICE</i> given output a line containing either ' ready' or ' device not ready'. If <i>DEVICE</i> is not found or there is another serious error then an error message will appear instead.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level or verbosity.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of this script is 0 when it is successful. Otherwise the exit status is that of the last sg_turs utility called. See the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by D. Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2013 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_turs (sg3_utils)</b></p>
