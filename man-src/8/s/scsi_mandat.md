---
title: "scsi_mandat(8)"
name: "scsi_mandat"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi_mandat/"
description: "scsi_mandat – check SCSI device support for mandatory commands"
---

<p>scsi_mandat – check SCSI device support for mandatory commands</p> <h2>SYNOPSIS</h2>
<pre><code>scsi_mandat [--help] [--log] [--quiet]
    [--verbose] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>This bash shell script calls several SCSI commands on the given <i>DEVICE</i>. These SCSI commands are considered mandatory (although that varies a little depending on which standard/draft the <i>DEVICE</i> complies with). The results of each test and a pass/fail count are output.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-L</b>, <b>--log</b></dt> 
<dd>the output to stderr (from each SCSI command executed) is appended to a file called 'scsi_mandat.err' in the current working directory.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>the amount of output is reduced and typically only the pass/fail count is output.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level or verbosity.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of this script is the number of &quot;bad&quot; errors found. So an exit status of 0 means all mandatory SCSI commands worked as expected.</p> <h2>AUTHORS</h2>
<p>Written by D. Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2013 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_inq,sg_luns,sg_turs,sg_requests,sg_vpd,sg_senddiag (sg3_utils)</b></p>
