---
title: "sg_get_lba_status(8)"
name: "sg_get_lba_status"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_get_lba_status/"
description: "sg_get_lba_status – send SCSI GET LBA STATUS(16 or 32) command"
---

<p>sg_get_lba_status – send SCSI GET LBA STATUS(16 or 32) command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_get_lba_status [--16] [--32]
    [--blockhex] [--brief] [--element-id=EI]
    [--help] [--hex] [--inhex=FN] [--json[=JO]]
    [--lba=LBA] [--maxlen=LEN] [--raw] [--readonly]
    [--report-type=RT] [--scan-len=SL] [--verbose]
    [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send the SCSI GET LBA STATUS(16) or GET LBA STATUS(32) command to the <i>DEVICE</i> and output the response. The 16 byte command variant was introduced in (draft) SBC-3 revision 20 and devices that support logical block provisioning should support this command. The GET LBA STATUS(32) command was added in (draft) SBC-4 revision 14.</p>
<p>The default action is to decode the response into one LBA status descriptor per line then output a header and the status descriptors to stdout. The descriptor LBA is output in hex (prefixed by '0x') and the number of blocks is output in decimal followed by the provisioning status, LBA accessibility and additional status in decimal. The provisioning status can be in the range 0 to 15 of which only 0 (mapped or unknown), 1 (unmapped), 2 (anchored), 3 (mapped) and 4 (unknown) are used currently. The amount of output can be reduced by the <i>--brief</i> option.</p>
<p>Rather than send this SCSI command to <i>DEVICE</i>, if the <i>--inhex=FN</i> option is given, then the contents of the file named <i>FN</i> are decoded as ASCII hex and then processed if it was the response of this command.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-S</b>, <b>--16</b></dt> 
<dd>send SCSI GET LBA STATUS(16) command which is the 16 byte variant. In the absence of the <i>--16</i> or the <i>--32</i> options the SCSI GET LBA STATUS(16) command is sent. If both <i>--16</i> and the <i>--32</i> options are given then the GET LBA STATUS(16) command is sent.</dd> 
<dt><b>-T</b>, <b>--32</b></dt> 
<dd>send SCSI GET LBA STATUS(32) command which is the 32 byte variant. When given together with the <i>--16</i> option then this option is ignored (so the GET LBA STATUS(16) command is sent).</dd> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>when use once then one LBA status descriptor per line is output to stdout. Each line has this format: &quot;0x&lt;descriptor_LBA&gt; 0x&lt;blocks&gt; &lt;provisioning_status&gt; &lt;additional_status&gt;&quot;. So the descriptor's starting LBA and number of blocks are output in hex while the provisioning status and additional status are in decimal. When used twice (e.g. '-bb' or '--brief --brief') then the provisioning status of the given <i>LBA</i> (or LBA 0 if the <i>--lba</i> option is not given) is output to stdout. A check is made that the given <i>LBA</i> lies in the range of the first returned LBA status descriptor (as it should according to SBC-3 revision 20) and warnings are sent to stderr if it doesn't.</dd> 
<dt><b>-B</b>, <b>--blockhex</b></dt> 
<dd>the number of blocks in each LBA status descriptor is usually displayed in decimal. An exception is when the <i>--brief</i> option is given in which case it is shown in hexadecimal. When the option is given once, both cases are output in hexadecimal. When the option is given twice, both cases are output in decimal.</dd> 
<dt><b>-e</b>, <b>--element-id</b>=<i>EI</i></dt> 
<dd>where <i>EI</i> is the element identifier of the physical element for which the LBAs shall be reported based on the value in the report type field (i.e. <i>RT</i>). This option is only active with the SCSI GET LBA STATUS(32) command (i.e. it is ignored if the GET LBA STATUS(16) command is sent). <br/> Valid element identifiers are non-zero. The default value of <i>EI</i> is 0 which means in the context that no element identifier is specified.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output response to this command in ASCII hex. To produce hex output suitable for a later invocation to fetch with the <i>--inhex=FN</i> option, use this option three times. The short form option makes this more convenient: '-HHH'.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>where <i>FN</i> is a filename whose contents are assumed to be ASCII hexadecimal bytes. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If <i>DEVICE</i> is also given then it is ignored. If the <i>--raw</i> option is also given then the contents of <i>FN</i> are treated as binary.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-l</b>, <b>--lba</b>=<i>LBA</i></dt> 
<dd>where <i>LBA</i> is the starting Logical Block Address (LBA) to check the provisioning status for. Note that the <i>DEVICE</i> chooses how many following blocks that it will return provisioning status for.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given then 24 is used. 24 is enough space for the response header and one LBA status descriptor. <i>LEN</i> should be 8 plus a multiple of 16 (e.g. 24, 40, and 56 are suitable).</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary (to stdout) unless the <i>--inhex=FN</i> option is also given. In that case the input file name (<i>FN</i>) is decoded as binary (and the output is _not_ in binary).</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-t</b>, <b>--report-type</b>=<i>RT</i></dt> 
<dd>where <i>RT</i> is 0 for report all LBAs; 1 for report LBAs using non-zero provisioning status; 2 for report LBAs that are mapped; 3 for report LBAs that are de-allocated; 4 for report LBAs that are anchored; 16 for report LBAs that may return an unrecovered error. The REPORT TYPE field was added to the GET LBA STATUS cdb in sbc4r12. <br/> Since the REPORT TYPE field is newer than the command, the response contains the RTP bit to indicate whether or not the <i>DEVICE</i> acts on the REPORT TYPE field (set when it does act on it, clear otherwise).</dd> 
<dt><b>-s</b>, <b>--scan-len</b>=<i>SL</i></dt> 
<dd>where <i>SL</i> is the scan length which is the maximum number of contiguous logical blocks to be scanned for logical blocks that meet the given report type (i.e. <i>RT</i>). This option is only active with the SCSI GET LBA STATUS(32) command (i.e. it is ignored if the GET LBA STATUS(16) command is sent). <br/> The default value of <i>SL</i> is 0 which should be interpreted by the <i>DEVICE</i> as there is no limits to the number of LBAs that shall be scanned.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output). Additional output caused by this option is sent to stderr.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>In SBC-3 revision 25 the calculation associated with the Parameter Data Length field in the response was modified. Prior to that the byte offset was 8 and in revision 25 it was changed to 4.</p>
<p>For a discussion of logical block provisioning see section 4.7 of sbc4r14.pdf at https://www.t10.org (or the corresponding section of a later draft).</p> <h2>EXAMPLES</h2>
<p>This example uses a &quot;canned&quot; hex file rather than a real <i>DEVICE</i>.</p>
<p> <br/> # cd &lt;folder at root of sg3_utils source package&gt; <br/> # sg_get_lba_status --inhex=inhex/get_lba_status.hex</p>
<p> <br/> Command completed due to meeting capacity of medium <br/> RTP=0x0 <br/> [1] LBA: 0x0 blocks: 287453952 mapped (or unknown); LBA accessibility not reported <br/> [2] LBA: 0x11223300 blocks: 68 deallocated; LBA access not reported [may contain unrecovered errors] <br/> [3] LBA: 0x11223344 blocks: 51 deallocated; LBA extent inaccessible [may contain unrecovered errors]</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_get_lba_status is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2022 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_write_same,sg_unmap,sg3_utils,sg3_utils_json(sg3_utils)</b></p>
