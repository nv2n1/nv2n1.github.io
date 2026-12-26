---
title: "sg_rtpg(8)"
name: "sg_rtpg"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_rtpg/"
description: "sg_rtpg – send SCSI REPORT TARGET PORT GROUPS command"
---

<p>sg_rtpg – send SCSI REPORT TARGET PORT GROUPS command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_rtpg [--decode] [--help] [--hex]
    [--raw] [--readonly] [--verbose] [--version]
    DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send a SCSI REPORT TARGET PORT GROUPS command to <i>DEVICE</i> and outputs the response.</p>
<p>Target port group access is described in SPC-3 and SPC-4 found at www.t10.org . The most recent draft of SPC-4 is revision 37 in which target port groups are described in section 5.15 .</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-d</b>, <b>--decode</b></dt> 
<dd>decodes the status code and asymmetric access state from each target port group descriptor returned. The default action is not to decode these values.</dd> 
<dt><b>-e</b>, <b>--extended</b></dt> 
<dd>use extended header format for parameter data. This sets the PARAMETER DATA FORMAT field in the cdb to 1.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output response in hex (rather than partially or fully decode it).</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary to stdout.</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>The Report Target Port Groups command should be supported whenever the TPGS bits in a standard INQUIRY response are greater than zero. [View with sg_inq utility.]</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_rtpg is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2014 Christophe Varoqui and Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_inq(sg3_utils)</b></p>
