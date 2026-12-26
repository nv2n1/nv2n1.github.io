---
title: "scsi_temperature(8)"
name: "scsi_temperature"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi_temperature/"
description: "scsi_temperature – fetch the temperature of a SCSI device"
---

<p>scsi_temperature – fetch the temperature of a SCSI device</p> <h2>SYNOPSIS</h2>
<pre><code>scsi_temperature [--help] [--verbose]
    DEVICE [DEVICE]*</code></pre><h2>DESCRIPTION</h2>
<p>This bash shell script calls the sg_logs utility on each given <i>DEVICE</i> in order to find the device's temperature. The Temperature log page is checked first and if it is not available then the Informational Exceptions log page is checked.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level or verbosity.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of this script is 0 when it is successful. Otherwise the exit status is that of the last sg_logs utility called. See the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by D. Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2013 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_logs (sg3_utils)</b></p>
