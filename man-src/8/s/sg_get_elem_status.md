---
title: "sg_get_elem_status(8)"
name: "sg_get_elem_status"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_get_elem_status/"
description: "sg_get_elem_status – send SCSI GET PHYSICAL ELEMENT STATUS command"
---

<p>sg_get_elem_status – send SCSI GET PHYSICAL ELEMENT STATUS command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_get_elem_status [--brief] [--filter=FLT] [--help] [--hex] [--inhex=FN] [--json[=JO]] [--js-file=JFN] [--maxlen=LEN] [--raw] [--readonly] [--report-type=RT] [--starting=ELEM] [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send the SCSI GET PHYSICAL ELEMENT STATUS command to the <i>DEVICE</i> and output the response. That command was introduced in (draft) SBC-4 revision 16.</p>
<p>T10 drafts now speak of both 'physical' and 'storage' elements. The latter term is more specific (i.e. storage elements are a sub-set of physical elements) and refers to disk resources that control user data storage. An example of a storage element is the user data associated with a head on a spinning hard disk. When a storage element has been &quot;depopulated&quot; its former storage accessed via LBAs is no longer available. Physical elements are more general and includes storage elements and might include disk resources used for &quot;saved&quot; mode page settings amongst other things.</p>
<p>The default action of this utility is to decode the response into a header and up to 32 physical element status descriptors. The status descriptors are output one per line. The amount of output can be reduced by the <i>--brief</i> option.</p>
<p>Rather than send this SCSI command to <i>DEVICE</i>, if the <i>--inhex=FN</i> option is given, then the contents of the file named <i>FN</i> are decoded as ASCII hex (or binary if <i>--raw</i> is also given) and then processed as if it was the response of the GET PHYSICAL ELEMENT STATUS command.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>when used once, the output of each physical element status descriptor is reduced to: &lt;element_id&gt;: &lt;element_type&gt;,&lt;element_health&gt; . All three are output as decimal integers. When used twice the &quot;Element descriptors:&quot; line introducing the status descriptors is not output. When used three or more times only the response header is output.</dd> 
<dt><b>-f</b>, <b>--filter</b>=<i>FLT</i></dt> 
<dd>where <i>FLT</i> is placed in a two bit field called FILTER in the GET PHYSICAL ELEMENT STATUS command. Only two values are defined for that field: 0 for all element descriptors; 1 for those element descriptors that are outside 'spec' or have depopulation information to report. In both cases the REPORT TYPE and STARTING ELEMENT fields may further restrict (reduce) the number of element descriptors returned. The default value is zero.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output response to this command in ASCII hex. Each line of 16 bytes is preceded by an address or index, starting at 0 and the address is also in hex. If given twice then an ASCII rendering of each byte is appended to the line output. If given three or more times then only the ASCII hex of each byte is output, 16 bytes per line (i.e. so no leading address nor trailing ASCII rendering). This latter form is suitable for placing in a file and being used with the <i>--inhex=FN</i> option in a later invocation.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>where <i>FN</i> is a file name whose contents are assumed to be ASCII hexadecimal. If <i>DEVICE</i> is also given then <i>DEVICE</i> is ignored, a warning is issued and the utility continues, decoding the file named <i>FN</i>. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If the <i>--raw</i> option is also given then the contents of <i>FN</i> are treated as binary.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given then 1056 is used. 1056 is enough space for the response header plus 32 physical element status descriptors. <i>LEN</i> should be a multiple of 32 (e.g. 32, 64, and 96 are suitable).</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary (to stdout) unless the <i>--inhex=FN</i> option is also given. In that case the input file name (<i>FN</i>) is decoded as binary (and the output is _not_ in binary).</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-t</b>, <b>--report-type</b>=<i>RT</i></dt> 
<dd>where <i>RT</i> will be placed in the REPORT TYPE field of the GET PHYSICAL ELEMENT STATUS command. Currently only two values are defined: 0 for 'physical element' and 1: for 'storage element'. The default value is 0 .</dd> 
<dt><b>-s</b>, <b>--starting</b>=<i>ELEM</i></dt> 
<dd>where <i>ELEM</i> is placed in the STARTING ELEMENT field of the GET PHYSICAL ELEMENT STATUS command. Only physical elements with identifiers greater than, or equal to <i>ELEM</i> are returned. The default value is zero which, while it isn't a valid element identifier (since they must be non-zero), is given in an example in Annex L of SBC-4 revision 17. So an <i>ELEM</i> of zero is assumed to be valid in this context.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output). Additional output caused by this option is sent to stderr.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>The &quot;Warning - physical element status change&quot; additional sense code [0xb, 0x14] is special and should prompt an application client to call the GET PHYSICAL ELEMENT STATUS command. How this warning is triggered depends on the settings in the Informational Exceptions Control mode page [0xc, 0x0].</p>
<p>After detecting one or more out-of-spec storage elements the disk in question should either be decommissioned or have the REMOVE ELEMENT AND TRUNCATE (or ... AND MODIFY ZONES) command invoked to repair (and reduce the storage capacity) of the disk.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_get_elem_status is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_get_lba_status,sg3_utils,sg3_utils_json(sg3_utils)</b></p>
