---
title: "sg_rep_zones(8)"
name: "sg_rep_zones"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_rep_zones/"
description: "sg_rep_zones – send SCSI REPORT ZONES, REALMS or ZONE DOMAINS command"
---

<p>sg_rep_zones – send SCSI REPORT ZONES, REALMS or ZONE DOMAINS command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_rep_zones [--brief] [--domain] [--find=ZT] [--force] [--help] [--hex] [--inhex=FN] [--json[=JO]] [--js-file=JFN] [--locator=LBA] [--maxlen=LEN] [--num=NUM] [--partial] [--raw] [--readonly] [--realm] [--report=OPT] [--start=LBA] [--statistics] [--verbose] [--version] [--wp] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI REPORT ZONES, REPORT REALMS or REPORT ZONE DOMAINS command to <i>DEVICE</i> and decodes (or simply outputs) the data returned. These commands are found in the ZBC-2 draft standard, revision 12 (zbc2r12.pdf). Only the REPORT ZONES command is defined in the original ZBC standard (INCITS 536-2017) and it is the default for this utility.</p>
<p>The REPORT ZONE DOMAINS command will be sent (and decoded) when the <i>--domain</i> option is given. The REPORT REALMS command will be sent (and decoded) when the <i>--realm</i> option is given.</p>
<p>Rather than send a SCSI command to <i>DEVICE</i>, if the <i>--inhex=FN</i> option is given, then the contents of the file named <i>FN</i> are decoded as ASCII hex (or binary if <i>--raw</i> is also given) and then processed as if it was the response of the command. By default the REPORT ZONES command response is assumed; if the <i>--domain</i> or <i>--realm</i> option is given then the corresponding command response is assumed.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>even though a ZBC disk will typically limit the size of the response to the REPORT ZONES command (e.g. due to the &quot;allocation length&quot; field), this may still be potentially a lot of output. This option will only decode and output fields found in the response header plus fields from the last descriptor in the current response.</dd> 
<dt><b>-d</b>, <b>--domain</b></dt> 
<dd>send or decode the SCSI REPORT ZONE DOMAINS command.</dd> 
<dt><b>-F</b>, <b>--find</b>=<i>ZT</i></dt> 
<dd>where <i>ZT</i> is a zone type number or an abbreviation for a zone type. If <i>ZT</i> is prefixed by either '-' or '!' then the check for equality is inverted to be a check for inequality. IOWs it does a: find the first occurrence that is <b>not</b> the given zone type. <br/> The algorithm used by this option takes into account the <i>--hex</i>, <i>--maxlen=LEN</i>, <i>--num=NUM</i>, <i>--report=OPT</i> and <i>--start=LBA</i> options, if given, and ignores other options. It is only implemented for the Report zones command currently. The algorithm may call the Report zones command repeatedly, with the PARTIAL bit set and the Zone start LBA field being increased as it goes. This continues until either there is a match on the <i>ZT</i> condition, <i>--num=NUM</i> is exhausted or the number of zones is exhausted. <br/> The <i>ZT</i> numbers and abbreviations are listed when the <i>--help</i> option is given twice. Warning: using '!' for inverting the condition may not be so practical as the shell (e.g. bash) may interpret '!' as having special meaning. Placing single quotes around <i>ZT</i> fixes the problem for the bash shell (e.g. --find='!c' meaning find the first zone whose type is not conventional).</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>when decoding the response to this command, certain sanity checks are done and if they fail a message is sent to stderr and a non-zero exit status is set. If this option is given those sanity checks are bypassed.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit. When given twice, additional usage information is output.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response in hexadecimal to stdout. When used once the whole response is output in ASCII hexadecimal with a leading address (starting at 0) on each line. When used twice each zone descriptor in the response is output separately in hexadecimal. When used thrice the whole response is output in hexadecimal with no leading address (on each line). <br/> When this option is used twice, it can be useful with either the <i>--brief</i> or <i>--find=ZT</i> option to only output the header and zone descriptor in hex that those two options would otherwise print in ASCII in the absence of the <i>--hex</i> option. <br/> The output format when this option is given thrice is suitable for a later invocation with the <i>--inhex=FN</i> option.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>where <i>FN</i> is a file name whose contents are assumed to be ASCII hexadecimal. If <i>DEVICE</i> is also given then <i>DEVICE</i> is ignored, a warning is issued and the utility continues, decoding the file named <i>FN</i>. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If the <i>--raw</i> option is also given then the contents of <i>FN</i> are treated as binary. <br/> Note that by default this utility assumes then contents are the response from a REPORT ZONES command. Use the <i>--domain</i> or <i>--realm</i> option for decoding the other two commands.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-l</b>, <b>--locator</b>=<i>LBA</i></dt> 
<dd>where <i>LBA</i> plays a similar role as it does in <i>--start=LBA</i>. It is the field name used in the REPORT REALMS and REPORT ZONE DOMAINS commands.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given (or <i>LEN</i> is zero) then 16384 is used. The maximum allowed value of <i>LEN</i> is 2097152.</dd> 
<dt><b>-n</b>, <b>--num</b>=<i>NUM</i></dt> 
<dd>where <i>NUM</i> is the (maximum) number of zone descriptors to print out. The default value is zero which is taken to mean print out all zone descriptors returned by the REPORT ZONES command.</dd> 
<dt><b>-p</b>, <b>--partial</b></dt> 
<dd>set the PARTIAL bit in the cdb. Without the PARTIAL bit set a ZBC disk will attempt to form a response with all zones from <i>LBA</i> to the end of the disk. If there are a large number of zones (e.g. &gt; 10,000) this large response will be truncated so that it doesn't exceed the &quot;allocation length&quot; field in the cdb (see <i>--maxlen=LEN</i>). The advantage of doing this is that the number of (remaining) zones on the disk can be calculated. The disadvantage is the amount of time that may take. <br/> With the PARTIAL bit set in the cdb, only the number of zones implied by the &quot;allocation length&quot; field are fetched. This may be considerably faster than the same command without the PARTIAL bit set. <br/> When iterating through the zones on a ZBC disk, the process will be faster when the PARTIAL bit is set. Typically <i>--start=LBA</i> is set to zero or the [LBA + zone_length] of the last zone reported in the previous iteration.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary (to stdout) unless the <i>--inhex=FN</i> option is also given. In that case the input file name (<i>FN</i>) is decoded as binary (and the output is _not_ in binary (but may be hex)).</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-e</b>, <b>--realm</b></dt> 
<dd>send or decode the SCSI REPORT REALMS command.</dd> 
<dt><b>-o</b>, <b>--report</b>=<i>OPT</i></dt> 
<dd>where <i>OPT</i> will become the contents of the REPORTING OPTION field in the cdb. The reporting options differ between REPORT ZONES, REPORT ZONE DOMAINS and REPORT REALMS. If the <i>--help</i> option is given twice ( or the equivalent '-hh') a list of available reporting options (as of writing) for each command is output. <br/> The default value for REPORT ZONES is 0 which means report a list of all zones. Some other values are 1 for list zones with a zone condition of empty; 2 for list zones with a zone condition of implicitly opened; 3 for list zones with a zone condition of explicitly opened; 4 for list zones with a zone condition of closed; 5 for list zones with a zone condition of full; 6 for list zones with a zone condition of read only; 7 for list zones with a zone condition of offline. Other values are 0x10 for list zones with 'RWP recommended' set to true; 0x11 for list zones with non-sequential write resource active set to true, 0x3e for list zones apart from GAP zones, and 0x3f for list zones with a zone condition of 'not write pointer'.</dd> 
<dt><b>-s</b>, <b>--start</b>=<i>LBA</i></dt> 
<dd>where <i>LBA</i> is at the start or within the first zone to be reported. The default value is 0. If <i>LBA</i> is not a zone start LBA then the preceding zone start LBA is used for reporting. Assumed to be in decimal unless prefixed with '0x' or has a trailing 'h' which indicate hexadecimal. <br/> The zone start LBA field used in the REPORT ZONES command was changed to the zone domain/realm locator field for the two newer ZBC-2 commands. For this utility <i>--locator=LBA</i> and <i>--start=LBA</i> are interchangeable.</dd> 
<dt><b>-S</b>, <b>--statistics</b></dt> 
<dd>reviews all or a limited number of report zones, collects statistics and prints them (on stdout). The number of zones reviewed may be limited by any combination of <i>--num=NUM</i>, <i>--report=OPT</i> and <i>--start=LBA</i> options. The long option name may be abbreviated to <i>--stats</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-w</b>, <b>--wp</b></dt> 
<dd>print the write pointer (in hex) only. In the absence of errors, then a hex LBA will be printed on each line, one line for each zone. Can be usefully combined with the <i>--num=NUM</i> and <i>--start=LBA</i> options.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of sg_rep_zones is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_reset_wp,sg_zone,sg3_utils_json(sg3_utils),</b> <b>zbd(libzbd), blkzone(util-linux)</b></p>
