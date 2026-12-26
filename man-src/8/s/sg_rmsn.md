---
title: "sg_rmsn(8)"
name: "sg_rmsn"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_rmsn/"
description: "sg_rmsn – send SCSI READ MEDIA SERIAL NUMBER command"
---

<p>sg_rmsn – send SCSI READ MEDIA SERIAL NUMBER command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_rmsn [--help] [--raw] [--readonly]
    [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send a SCSI READ MEDIA SERIAL NUMBER command to <i>DEVICE</i> and outputs the response.</p>
<p>This command is described in SPC-3 found at www.t10.org . It was originally added to SPC-3 in revision 11 (2003/2/12). It is not an mandatory command and the author has not seen any SCSI devices that support it.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>sends the serial number (if found) to stdout. This output may contain non-printable characters (e.g. the serial number is padded with NULLs at the end so its length is a multiple of 4). The default action is to print the serial number out in ASCII-HEX with ASCII characters to the right. All error messages are sent to stderr.</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>opens the DEVICE read-only rather than read-write which is the default. The Linux sg driver needs read-write access for the SCSI READ MEDIA SERIAL NUMBER command but other access methods may require read-only access.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>Device identification information is also found in a standard INQUIRY response and its VPD pages (see sg_vpd). The relevant VPD pages are the &quot;device identification page&quot; (VPD page 0x83) and the &quot;unit serial number&quot; page (VPD page 0x80).</p>
<p>The MMC-4 command set for CD/DVD/HD-DVD/BD drives has a &quot;media serial number&quot; feature (0x109) [and a &quot;logical unit serial number&quot; feature]. These can be viewed with sg_get_config.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_rmsn is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2012 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_vpd(sg3_utils), sg_get_config(sg3_utils)</b></p>
