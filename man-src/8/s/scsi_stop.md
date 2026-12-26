---
title: "scsi_stop(8)"
name: "scsi_stop"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi_stop/"
description: "scsi_stop – stop (spin down) one or more SCSI disks"
---

<p>scsi_stop – stop (spin down) one or more SCSI disks</p> <h2>SYNOPSIS</h2>
<pre><code>scsi_stop [--help] [--verbose]
    [--wait] DEVICE [DEVICE]*</code></pre><h2>DESCRIPTION</h2>
<p>This bash shell script calls the sg_start utility on each given <i>DEVICE</i>. The purpose is to spin down (stop) each given <i>DEVICE</i>.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level or verbosity.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>wait for the spin down (stop) on each given <i>DEVICE</i> to complete. The default action is to do each stop in immediate mode.</dd>
</dl> <h2>NOTES</h2>
<p>The sg_start utility calls the SCSI START STOP UNIT command and can either start (spin up) or stop (spin down) a SCSI disk depending on the given command line options.</p> <h2>EXIT STATUS</h2>
<p>The exit status of this script is 0 when it is successful. Otherwise the exit status is that of the last sg_start utility called. See the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by D. Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2013 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_start (sg3_utils)</b></p>
