---
title: "sg_stream_ctl(8)"
name: "sg_stream_ctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_stream_ctl/"
description: "sg_stream_ctl – send SCSI STREAM CONTROL or GET STREAM STATUS command"
---

<p>sg_stream_ctl – send SCSI STREAM CONTROL or GET STREAM STATUS command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_stream_ctl [--brief] [--close] [--ctl=CTL] [--get] [--help] [--id=SID] [--maxlen=LEN] [--open] [--readonly] [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI STREAM CONTROL or GET STREAM STATUS command to the <i>DEVICE</i>. These commands, together with WRITE STREAM(16 and 32) and several fields in the Block Limits Extension VPD page [0xb7] support the streams concept. The stream commands were added in SBC-4 draft 8 (September 2015).</p>
<p>Both STREAM CONTROL and GET STREAM STATUS commands expect data from the <i>DEVICE</i> (referred to as 'data-in'). In the case of STREAM CONTROL only the 'open' (STR_CTL&lt;--0x1) actually needs the data-in as it contains the &quot;Assigned stream id&quot; if the open was successful. The assigned stream id should be used by subsequent WRITE STREAM commands and ultimately by the STREAM CONTROL close (STR_CTL&lt;--0x2). Valid stream ids are between 1 and 65535 inclusive.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>this option reduces the output of the GET STREAM STATUS command to just one number (in decimal) per line sent to stdout. Those numbers are the currently open stream ids. If an error occurs then -1 is sent to stdout and error related messages are sent to stderr. The default is to print more words (and fields) from the GET STREAM STATUS response.</dd> 
<dt><b>-c</b>, <b>--close</b></dt> 
<dd>selects the STREAM CONTROL command and sets STR_CTL&lt;--0x2 (i.e. 'close'). The <i>--id=SID</i> option should also be given because it defaults to 0 which is not a valid stream id.</dd> 
<dt><b>-C</b>, <b>--ctl</b>=<i>CTL</i></dt> 
<dd><i>CTL</i> is the value placed in the STR_CTL field of the STREAM CONTROL command (cdb). It is a two bit field so has 4 variants: 0 and 3 are reserved; 1 opens are new stream and 2 closes the given stream id. '--ctl=1' is equivalent to '--open' while '--ctl=2' is equivalent to '--close'.</dd> 
<dt><b>-g</b>, <b>--get</b></dt> 
<dd>selects the GET STREAM STATUS command. If the <i>--id=SID</i> option is also given the the response starts lists open stream ids from and including <i>SID</i>. If the <i>--id=SID</i> option is not given (or <i>SID</i> is 0) then all open stream id will be returned in the response (data-in) as long as the allocation length (defaults to 248 bytes which can be overridden by the <i>--maxlen=LEN</i> option) is long enough. This is the default action of this utility (i.e. GET STREAM STATUS command) if no &quot;selecting&quot; options are given.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-i</b>, <b>--id</b>=<i>SID</i></dt> 
<dd><i>SID</i> is a stream id, a value between 1 and 65535. It is used by STREAM CONTROL (close) to identify the stream to close. It is used by the GET STREAM STATUS command as the starting stream id (from and including); so stream ids that are less than <i>SID</i> will not appear in the response.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd><i>LEN</i> is the maximum length the response can be. It becomes the ALLOCATION LENGTH field in both commands. The default (in the absence of this option) is 8 bytes for STREAM CONTROL and 248 bytes for GET STREAM STATUS.</dd> 
<dt><b>-o</b>, <b>--open</b></dt> 
<dd>selects the STREAM CONTROL command and sets STR_CTL&lt;--0x1 (i.e. 'open'). If the <i>--id=SID</i> option is given then it is ignored. The user should observe the response as the &quot;Assigned stream id&quot; is printed on stdout if the open is successful, if not '-1' is sent to stdout and error messages are sent to stderr. If the <i>--brief</i> option is also given then the only thing sent to stdout is a number of the assigned stream id (1 to 65535 inclusive) or '-1' if there is an error.</dd> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>this option sets a 'read-only' flag when the underlying operating system opens the given <i>DEVICE</i>. This may not work since operating systems can not easily determine whether a pass-through command is a logical read or write operation on the media (or its metadata) so they take a risk averse stance and require read-write type permissions on the <i>DEVICE</i> open irrespective of what is performed by the pass-through.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>There are no special read commands for streams. This implies that &quot;normal&quot; READs (6, 10, 12, 16 or 32) can be used. Note that when a stream is closed, all resources associated with that stream id are removed, apart from the data in the written LBAs. To make sure the reading back data is not delayed too much by error recovery (in the presence of media errors) the user may set the RECOVERY TIME LIMIT field (RTL, units for non-zero values: milliseconds) in the 'Read-write error recovery' mode page. This can be done with the sdparm utility.</p>
<p>The SCSI WRITE STREAM (16 and 32) commands can be found in the sg_write_x utility in this package.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_stream_ctl is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_vpd,sg_write_x(sg3_utils); sdparm(sdparm)</b></p>
