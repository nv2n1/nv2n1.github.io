---
title: "sg_opcodes(8)"
name: "sg_opcodes"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_opcodes/"
description: "sg_opcodes – report supported SCSI commands or task management functions"
---

<p>sg_opcodes – report supported SCSI commands or task management functions</p> <h2>SYNOPSIS</h2>
<p>sg_opcodes [--alpha] [--compact] [--enumerate] [--help] [--hex] [--inhex=FN] [--json[=JO]] [--js-file=JFN] [--mask] [--mlu] [--no-inquiry] [--opcode=OP[,SA]] [--pdt=DT] [--raw] [--rctd] [--repd] [--sa=SA] [--tmf] [--unsorted] [--verbose] [--version] DEVICE</p><p>sg_opcodes [-a] [-c] [-e] [-H] [-i=FN] [-j] [-m] [-M] [-n] [-o=OP] [-p=DT] [-q] [-R] [-s=SA] [-t] [-u] [-v] [-V] [-?] DEVICE</p><h2>DESCRIPTION</h2>
<p>This utility sends a SCSI REPORT SUPPORTED OPERATION CODES or a REPORT SUPPORTED TASK MANAGEMENT FUNCTIONS command to the <i>DEVICE</i> and then outputs the response. The default action is to report supported operation codes. In this mode it will either list all supported commands or give detailed information on a specific command identified by the <i>--opcode=OP</i> option (perhaps with additional information from the <i>--sa=SA</i> option).</p>
<p>The name of a SCSI command depends on its peripheral device type (e.g. a disk). The REPORT SUPPORTED OPERATION CODES and REPORT SUPPORTED TASK MANAGEMENT FUNCTIONS commands are not supported in the MMC command set for CD and DVD devices. This utility does an INQUIRY to obtain the peripheral device type and prints out the vendor, product and revision strings.</p>
<p>A similar facility to query supported operation codes previously was available via the CmdDt bit in the SCSI INQUIRY command (see <a href="/docs/linux/man/8-sg_inq/">sg_inq</a>(8)). However that facility was made obsolete and replaced by the REPORT SUPPORTED OPERATION CODES command in SPC-3 (revision 4) during February 2002.</p>
<p>This utility supports two command line syntaxes, the preferred one is shown first in the synopsis and explained in this section. A later section on the old command line syntax outlines the second group of options.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--alpha</b></dt> 
<dd>when all supported commands are being listed there is no requirement for the device server (i.e. the <i>DEVICE</i>) to sort the list of commands. When this option is given the list of supported commands is sorted by name (alphabetically). When this option and the <b>--unsorted</b> option are both _not_ given then the list of supported commands is sorted numerically (first by operation code and then by service action).</dd> 
<dt><b>-c</b>, <b>--compact</b></dt> 
<dd>some command names, especially those associated with some service actions, are getting longer. This may cause line wrap in the one line per command mode on some terminals. When this option is given the opcode and service action fields are combined into a single field with the service action, prefixed by a comma shown directly after the opcode. If there is no service action associated with the command, then the comma and the service action are not shown after the opcode. The CDB size field is not shown when this option is given.</dd> 
<dt><b>-e</b>, <b>--enumerate</b></dt> 
<dd>this option prints the name of the SCSI command based on the given opcode, peripheral device type and optionally the service action. If given, <i>DEVICE</i> is ignored. The opcode, peripheral device type and service action default to zero if not given. Thus if this option is the only option given then &quot;Test Unit ready&quot; is output since its opcode is 0, it has no service action and it is common to all peripheral device types since it is defined in the SCSI Primary Commands (SPC) standard(s).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>outputs the usage message summarizing command line options then exits. Ignores <i>DEVICE</i> if given.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>outputs the response in ASCII hexadecimal to stdout. When used once or twice, each line starts with a relative (hex) address starting at 0 on the first hex line output. The difference is when used twice the hexadecimal bytes are rendered in ASCII at the right of each line; non-printable characters are replaced by &quot;.&quot; . <br/> When used three or more times, there is no leading relative address on each line. This output is suitable for being redirected to a file which can later by given to the <i>--inhex=FN</i> option.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>where <i>FN</i> is a file name whose contents are assumed to be ASCII hexadecimal. If <i>DEVICE</i> is also given then <i>DEVICE</i> is ignored, a warning is issued and the utility continues, decoding the file named <i>FN</i>. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If the <i>--raw</i> option is also given then the contents of <i>FN</i> are treated as binary.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-m</b>, <b>--mask</b></dt> 
<dd>additionally prints out the cdb mask in hex. So a 12 byte cdb will have a 12 byte hexadecimal mask. If the hexadecimal is expanded (mentally) to binary then a &quot;1&quot; means the corresponding position in the cdb may be set. And &quot;0&quot; means the corresponding position in the cdb must not be set. For &quot;0&quot; mask positions that a user tries to set in a cdb, the device may either ignore it or report an error, typically with a sense key of &quot;illegal request&quot;.</dd> 
<dt><b>-M</b>, <b>--mlu</b></dt> 
<dd>additionally prints out an indication (0 or 1) whether the command effects all logical units in the containing target. MLU (Multiple Logical Units) is a bit in the REPORT SUPPORTED OPERATION CODES response introduced by proposal 18-045r1 (and possibly in spc5r20). Without the option, the default output format which lists all opcodes, does not include a MLU indication.</dd> 
<dt><b>-n</b>, <b>--no-inquiry</b></dt> 
<dd>Prior to calling a SCSI REPORT SUPPORTED OPERATION CODES or a REPORT SUPPORTED TASK MANAGEMENT FUNCTIONS command, a SCSI INQUIRY command is performed. The reason is to determine the peripheral device type (pdt) of the <i>DEVICE</i> as this is helpful in translating operation codes to the command names. By default this utility prints a summary of INQUIRY command response on stdout. If this option (or the <i>--raw</i> option) is given then that summary is not printed on stdout.</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>Switch to older style options. Please use as first option.</dd> 
<dt><b>-o</b>, <b>--opcode</b>=<i>OP[,SA]</i></dt> 
<dd>the <i>DEVICE</i> will be queried for the given operation code (i.e. the <i>OP</i> value) which is the first byte of a SCSI command. Optionally, if a <i>SA</i> value is given, it will be used as that SCSI command's service action. Note that <i>OP</i> and <i>OP,0</i> are not the same thing, as SCSI does allow the service action to be 0 (but not in this command). <i>OP</i> and <i>SA</i> are decimal unless prefixed by &quot;0x&quot; or they have a trailing &quot;h&quot;. <i>OP</i> should be in the range 0 to 255 (0xff) inclusive. <i>SA</i> should be in the range 0 to 65535 (0xffff) inclusive. When this option is not given then all available SCSI commands supported by the <i>DEVICE</i> are listed.</dd> 
<dt><b>-p</b>, <b>--pdt</b>=<i>DT</i></dt> 
<dd>where <i>DT</i> is the peripheral device type. This is used together with the <i>--enumerate</i> to differentiate when a command opcode (and perhaps service action) is shared by multiple device types. <br/> Numerical values between -1 and 31 (inclusive) may be used where -1 implies what is in SPC. Names like 'tape', 'disk' and 'processor' may also be given. <br/> This option may also be used with the <i>--no-inquiry</i> option to suppress this utility doing an INQUIRY command since the main reason for doing that is to find the peripheral device type of the <i>DEVICE</i>.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary (to stdout) unless the <i>--inhex=FN</i> option is also given. In that case the input file name (<i>FN</i>) is decoded as binary (and the output is _not_ in binary (but may be hex)).</dd> 
<dt><b>-R</b>, <b>--rctd</b></dt> 
<dd>set report command timeout descriptor (RCTD) bit in the cdb. The response may or may not contain command timeout descriptors. If available they are output. If supported there are two values: a nominal command timeout and a recommended command timeout. Both have units of seconds. A value of zero means that no timeout is indicated and this is shown in the corresponding decoded output as &quot;-&quot;.</dd> 
<dt><b>-q</b>, <b>--repd</b></dt> 
<dd>set read extended parameter data (REPD) bit in the report task management functions cdb. 16 bytes rather than the default 4 bytes expected in the response. This was added in SPC-4 (revision 26).</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SA</i></dt> 
<dd>the <i>DEVICE</i> will be queried for a command with the given service action (i.e. the <i>SA</i> value). Used in conjunction with the <i>--opcode=OP</i> option. If this option is not given, <i>--opcode=OP</i> is given and the command in question does have a service action then a value of 0 will be assumed. <i>SA</i> is decimal and expected to be in the range 0 to 65535 (0xffff) inclusive.</dd> 
<dt><b>-t</b>, <b>--tmf</b></dt> 
<dd>list supported task management functions. This is done with the SCSI REPORT SUPPORTED TASK MANAGEMENT FUNCTIONS command. When this option is chosen the <i>--alpha</i>, <i>--opcode=OP</i>, <i>--rctd</i>, <i>--sa=SA</i> and <i>--unsorted</i> options are ignored.</dd> 
<dt><b>-u</b>, <b>--unsorted</b></dt> 
<dd>when all supported commands are being listed there is no requirement for the device server (i.e. the <i>DEVICE</i>) to sort the list of commands. When this option is given the list of supported commands is in the order given by the <i>DEVICE</i>. When this option is not given the supported commands are sorted numerically (first by operation code and then by service action).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print out version string then exit.</dd>
</dl> <h2>NOTES</h2>
<p>As of SPC-5 revision 8 the recognized task management functions are: abort set, abort task set, clear ACA, clear task set, logical unit reset, query task, query asynchronous event, query task set, and I_T nexus reset. In SPC-4 revision 26 target reset and wakeup task management functions were made obsolete.</p>
<p>In the 2.4 series of Linux kernels the <i>DEVICE</i> must be a SCSI generic (sg) device. In the 2.6 series block devices (e.g. SCSI disks and DVD drives) can also be specified. For example &quot;sg_opcodes /dev/sda&quot; will work in the 2.6 series kernels.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_opcodes is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>OLDER COMMAND LINE OPTIONS</h2>
<p>The options in this section were the only ones available prior to sg3_utils version 1.23 . Since then this utility defaults to the newer command line options which can be overridden by using <i>--old</i> (or <i>-O</i>) as the first option. See the ENVIRONMENT VARIABLES section for another way to force the use of these older command line options.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>sort command alphabetically. Equivalent to <i>--alpha</i> in main description.</dd> 
<dt><b>-c</b></dt> 
<dd>see the <i>--compact</i> option above.</dd> 
<dt><b>-e</b></dt> 
<dd>see the <i>--enumerate</i> option above.</dd> 
<dt><b>-H</b></dt> 
<dd>see the <i>--hex</i> option above.</dd> 
<dt><b>-m</b></dt> 
<dd>see the <i>--mask</i> option above.</dd> 
<dt><b>-n</b></dt> 
<dd>don't print a summary of the SCSI INQUIRY response on stdout.</dd> 
<dt><b>-N</b>, <b>--new</b></dt> 
<dd>Switch to the newer style options.</dd> 
<dt><b>-o</b>=<i>OP</i></dt> 
<dd>the <i>DEVICE</i> will be queried for the given operation code (i.e. <i>OP</i>) which is the first byte of a SCSI command. <i>OP</i> is hexadecimal and expected to be in the range 0 to ff inclusive. When this option is not given then all available SCSI commands supported by the <i>DEVICE</i> are listed.</dd> 
<dt><b>-p</b>=<i>DT</i></dt> 
<dd>see the <i>--pdt=DT</i> option above.</dd> 
<dt><b>-q</b></dt> 
<dd>set the read extended parameter data (REPD) bit in report TMF cdb. Equivalent to <i>--repd</i> in main description.</dd> 
<dt><b>-R</b></dt> 
<dd>set the report command timeout descriptor (RCTD) bit in cdb. Equivalent to <i>--rctd</i> in main description.</dd> 
<dt><b>-s</b>=<i>SA</i></dt> 
<dd>the <i>DEVICE</i> will be queried for a command with the given service action (i.e. <i>SA</i>). Used in conjunction with the <i>-o=OP</i> option. If this option is not given, <i>-o=OP</i> is given and the command in question does have a service action then a value of 0 will be assumed. <i>SA</i> is hexadecimal and expected to be in the range 0 to ffff inclusive.</dd> 
<dt><b>-t</b></dt> 
<dd>list supported task management functions. Equivalent to <i>--tmf</i> in the main description.</dd> 
<dt><b>-u</b></dt> 
<dd>output all supported commands in the order given by <i>DEVICE</i>. Equivalent to <i>--unsorted</i> in main description.</dd> 
<dt><b>-v</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b></dt> 
<dd>print out version string then exit.</dd> 
<dt><b>-?</b></dt> 
<dd>output usage message. Ignore all other parameters.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The examples in this page use Linux device names. For suitable device names in other supported Operating Systems see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p>
<p>To see the information about a specific command give its operation code to the '--op=' option. A command line invocation is shown first followed by a typical response:</p>
<p> <br/> # sg_opcodes --op=93h /dev/sdb</p>
<p> <br/> Opcode=0x93 <br/> Command_name: Write same(16) <br/> Command supported [conforming to SCSI standard] <br/> Usage data: 93 e2 00 00 00 00 ff ff ff ff 00 00 ff ff 00 00</p>
<p>The next example shows the supported task management functions:</p>
<p> <br/> # sg_opcodes --tmf -n /dev/sdb</p>
<p>Task Management Functions supported by device: <br/> Abort task <br/> Abort task set <br/> Clear ACA <br/> Clear task set <br/> Logical unit reset <br/> Query task</p>
<p>Enumerate can be used to look up a SCSI command name in the absence of a device that supports that command. The opcode and service action (if required) should be supplied:</p>
<p> <br/> # sg_opcodes --enumerate --op=0x9b,0xa</p>
<p> <br/> SCSI command: <br/> Read buffer(16), read data from echo buffer</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since sg3_utils version 1.23 the environment variable SG3_UTILS_OLD_OPTS can be given. When it is present this utility will expect the older command line options. So the presence of this environment variable is equivalent to using <i>--old</i> (or <i>-O</i>) as the first command line option.</p> <h2>AUTHOR</h2>
<p>Written by Douglas Gilbert</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2023 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_inq,sg3_utils_json(sg3_utils)</b></p>
