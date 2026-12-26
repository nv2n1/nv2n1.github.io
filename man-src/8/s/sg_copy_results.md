---
title: "sg_copy_results(8)"
name: "sg_copy_results"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_copy_results/"
description: "sg_copy_results – send SCSI RECEIVE COPY RESULTS command (XCOPY related)"
---

<p>sg_copy_results – send SCSI RECEIVE COPY RESULTS command (XCOPY related)</p> <h2>SYNOPSIS</h2>
<pre><code>sg_copy_results
    [--failed|--params|--receive|--status]
    [--help] [--hex] [--list_id=ID] [--readonly]
    [--verbose] [--version] [--xfer_len=BTL]
  DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>This utility is designed to query the status of the SCSI Extended Copy (XCOPY) facility (see SPC-3 revision 23 sections 6.3 and 6.17), present in some modern storage arrays. This utility sends a SCSI RECEIVE COPY RESULTS command to the given <i>DEVICE</i> and displays the response.</p>
<p>During the draft stages of SPC-4 the T10 committee has expanded the XCOPY command so that it now has two variants: &quot;LID1&quot; (for a List Identifier length of 1 byte) and &quot;LID4&quot; (for a List Identifier length of 4 bytes). This utility supports the older, LID1 variant which is also found in SPC-3 and earlier. While the LID1 variant in SPC-4 is command level (binary) compatible with XCOPY as defined in SPC-3, some of the command naming has changed. This utility uses the older, SPC-3 XCOPY names.</p>
<p>The command has four distinct modes of operation, distinguished by the service action field:</p>
<dl> 
<dt><b>COPY STATUS [SPC-4: RECEIVE COPY STATUS(LID1)]</b></dt> 
<dd>Displays the current status of the EXTENDED COPY command identified by the list id field.</dd> 
<dt><b>RECEIVE DATA [SPC-4: RECEIVE COPY DATA(LID1)]</b></dt> 
<dd>Return the held data read by the EXTENDED COPY command identified by the list id field. This option is only meaningful if the respective segment descriptor are supported.</dd> 
<dt><b>OPERATING PARAMETERS [SPC-4: RECEIVE COPY OPERATING PARAMETERS]</b></dt> 
<dd>Return copy manager operating parameters. This option is also useful to determine if the SCSI Extended Copy facility is supported.</dd> 
<dt><b>FAILED SEGMENT DETAILS [SPC-4: RECEIVE COPY FAILURE DETAILS(LID1)]</b></dt> 
<dd>Return copy target device sense data and other information about any failed segments.  </dd>
</dl> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-f</b>, <b>--failed</b></dt> 
<dd>sets the service action field to FAILED SEGMENT DETAILS [4].</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>prints out the response buffer in hex.</dd> 
<dt><b>-l</b>, <b>--list_id</b>=<i>ID</i></dt> 
<dd>sets the list identifier field to <i>ID</i> (default: 0).</dd> 
<dt><b>-p</b>, <b>--params</b></dt> 
<dd>sets the service action field to OPERATING PARAMETERS [3]. This is the default.</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-r</b>, <b>--receive</b></dt> 
<dd>sets the service action field to RECEIVE DATA [1].</dd> 
<dt><b>-s</b>, <b>--status</b></dt> 
<dd>sets the service action field to COPY STATUS [0].</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-x</b>, <b>--xfer_len</b>=<i>BTL</i></dt> 
<dd>sets the allocation length field to <i>BTL</i>. It is the byte transfer length and is the maximum (byte) size of the response. <i>BTL</i> must be less than 10000 and defaults to 520.</dd>
</dl> <h2>NOTES</h2>
<p>Decoding of <i>RECEIVE DATA</i> service action is not implemented.</p>
<p>In a similar way the functionality of sg_xcopy has been ported to the more general ddpt utility (and package), the functionality of this utility has been ported to the ddptctl utility.</p> <h2>EXAMPLES</h2>
<p>Query the operating parameters for a device:</p>
<p># sg_copy_results -p /dev/sdo <br/> Receive copy results (report operating parameters): <br/> Supports no list identifier: no <br/> Maximum target descriptor count: 2 <br/> Maximum segment descriptor count: 1 <br/> Maximum descriptor list length: 92 bytes <br/> Maximum segment length: 33553920 bytes <br/> Inline data not supported <br/> Held data limit: 0 bytes <br/> Maximum stream device transfer size: 0 bytes <br/> Total concurrent copies: 0 <br/> Maximum concurrent copies: 255 <br/> Data segment granularity: 512 bytes <br/> Inline data granularity: 1 bytes <br/> Held data granularity: 1 bytes <br/> Implemented descriptor list: <br/> Segment descriptor 0x02: Copy from block device to block device <br/> Target descriptor 0xe4: Identification descriptor</p>
 <h2>EXIT STATUS</h2>
<p>The exit status of sg_copy_results is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012-2014 Hannes Reinecke and Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_xcopy(sg3_utils), ddpt,ddptctl(ddpt)</b></p>
