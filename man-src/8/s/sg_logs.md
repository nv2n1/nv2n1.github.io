---
title: "sg_logs(8)"
name: "sg_logs"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_logs/"
description: "sg_logs – access log pages with SCSI LOG SENSE command"
---

<p>sg_logs – access log pages with SCSI LOG SENSE command</p> <h2>SYNOPSIS</h2>
<p>sg_logs [--ALL] [--all] [--brief] [--exclude] [--filter=FL] [--full] [--hex] [--json[=JO]] [--js-file=JFN] [--list] [--maxlen=LEN] [--name] [--no_inq] [--page=PG] [--paramp=PP] [--pcb] [--ppc] [--pdt=DT] [--raw] [--readonly] [--sp] [--temperature] [--transport] [--undefined] [--vendor=VP] [--verbose] DEVICE</p><p>sg_logs --inhex=FN [--ALL] [--all] [--brief] [--exclude] [--filter=FL] [--full] [--hex] [--json[=JO]] [--js-file=JFN] [--list] [--name] [--page=PG] [--pdt=DT] [--raw] [--undefined] [--vendor=VP]</p><p>sg_logs --select [--control=PC] [--page=PG] [--raw] [--reset] [--sp] [--verbose] DEVICE</p><p>sg_logs --enumerate [--filter=FL] [--help] [--vendor=VP] [--version]</p><p>sg_logs [-a] [-A] [-b] [-c=PC] [-D=DT] [-e] [-E] [-f=FL] [-F] [-h] [-H] [-i=FN] [-l] [-L] [-m=LEN] [-M=VP] [-n] [-p=PG] [-paramp=PP] [-pcb] [-ppc] [-r] [-R] [-select] [-sp] [-t] [-T] [-u] [-v] [-V] [-?] [-x] DEVICE</p><h2>DESCRIPTION</h2>
<p>This utility sends a SCSI LOG SENSE command to the <i>DEVICE</i> and then outputs the response. The LOG SENSE command is used to fetch log pages which, if known, are decoded by default. When the <i>--reset</i> and/or <i>--select</i> option is given then a SCSI LOG SELECT command is issued to the <i>DEVICE</i>. Alternatively one or more log page responses can be in a file read using the <i>--inhex=FN</i> option; in this case those responses are decoded and the <i>DEVICE</i> argument, if given, is ignored.</p>
<p>In SPC-4 revision 5 the subpage code was introduced to both the LOG SENSE and LOG SELECT command. At the same time a page code field was introduced to the to the LOG SELECT command. The log subpage code can range from 0 to 255 (0xff) inclusive. The subpage code value 255 can be thought of as a wildcard.</p>
<p>The SYNOPSIS section above is divided into five forms. The first form shows the options that can be used to send a LOG SENSE command to the <i>DEVICE</i> and decode its response. The second form fetches data from a file (named <i>FN</i>) and decodes it as if it were a response from a LOG SENSE command. The third form shows the options that can be used to send a LOG SELECT command. The fourth form groups various management options. The last form shows the older, deprecated command line interface which is maintained for backward compatibility.</p>
<p>When no options are given, just a <i>DEVICE</i>, that is equivalent to calling this utility with the <i>--list</i> option. In that case the names of the supported log pages (but not subpages) are listed out.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well. The options are arranged in alphabetical order based on the long option name.</p>
<dl> 
<dt><b>-A</b>, <b>--ALL</b></dt> 
<dd>fetch and decode all the log pages and subpages supported by the <i>DEVICE</i>. This requires a two stage process: first the &quot;supported log pages and subpages&quot; log page is fetched, then for each entry in its response, the corresponding log page (or subpage) is fetched and displayed. Note that there are many SCSI devices that do not support LOG SENSE subpages and respond to this option with an illegal request sense key. In this case this utility continues by fetching the supported log pages log page instead. In other words if the <i>--ALL</i> option fails then the <i>--all</i> is used instead. The reason is that almost certainly the <i>DEVICE</i> does not have any log subpages to report. <br/> To force an error if the fetch of the supported log pages and subpages log page fails use both the <i>--ALL</i> and <i>--full</i> options. <br/> Since some vendors don't list all log pages in the &quot;supported log pages and subpages&quot; log page, the '-lll' option can be given in addition. This will merge both &quot;supported ...&quot; log pages then, from that resultant merged list, fetch page contents. <br/> This option overrides the <i>--page=PG</i> if the latter is also given.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>outputs all the log pages supported by the <i>DEVICE</i>. This requires a two stage process: first the &quot;supported log pages&quot; log page is fetched, then for each entry in its response, the corresponding log page is fetched and displayed. When used twice (e.g. '-aa') all log pages and subpages are fetched. <br/> This option overrides the <i>--page=PG</i> if the latter is also given.</dd> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>shorten the amount of output for some log pages. For example the Tape Alert log page only outputs parameters whose flags are set when <i>--brief</i> is given.</dd> 
<dt><b>-c</b>, <b>--control</b>=<i>PC</i></dt> 
<dd>accepts 0, 1, 2 or 3 for the <i>PC</i> argument: <br/> <b>0</b> : current threshold values <br/> <b>1</b> : current cumulative values <br/> <b>2</b> : default threshold values <br/> <b>3</b> : default cumulative values <br/> The default value is 1 (i.e. current cumulative values).</dd> 
<dt><b>-e</b>, <b>--enumerate</b></dt> 
<dd>this option is used to output information held in this utility's internal tables about known log pages including their name, acronym and fields. If given, the <i>DEVICE</i> argument is ignored. When given once (e.g. '-e') all known pages are listed, sorted in ascending alphabetical acronym order. <br/> When given twice, vendor pages are excluded. When given three times, all known pages are listed, sorted in ascending numeric order listed; when given four times, vendor pages are excluded from the numeric order. <br/> The <i>--filter=FL</i> and <i>--verbose</i> options reduce the output of the enumeration.</dd> 
<dt><b>-E</b>, <b>--exclude</b></dt> 
<dd>this option excludes vendor specific pages and parameters from the output. Trying to decode vendor specific pages and parameters does not necessarily work well for many reasons. This option limits the output to pages and parameters defined by T10. <br/> Only parameter fields identified in the drafts as 'vendor specific' are excluded. So parameters codes identified as 'reserved' are shown.</dd> 
<dt><b>-f</b>, <b>--filter</b>=<i>FL</i></dt> 
<dd><i>FL</i> is either a parameter code when <i>DEVICE</i> is given, or a peripheral device type (pdt) (or other) if <i>--enumerate</i> is given. <br/> In the parameter code case <i>FL</i> is a value between 0 and 65535 (0xffff) and only the parameter section matching that code is output. If the <b>--hex</b> option is given the log parameter is output in hexadecimal rather than decoding it. If the <b>--hex</b> option is used twice then the leading address on each line of hex is removed. If the <b>--raw</b> option is given then the log parameter is output in binary. Most log pages contain one or more log parameters. Examples of those that don't follow that convention are those pages that list supported log pages (and subpages). <br/> In the <i>--enumerate</i> case, when <i>FL</i> &gt;= zero it is taken as a pdt value and only log pages associated with that pdt plus generic pages listed in SPC are enumerated. If <i>FL</i> is -1 then the filter does nothing which is the same as not giving this option; when <i>FL</i> is -2 then only generic pages listed in SPC are enumerated. If <i>FL</i> is -10 then only generic direct access like (e.g. disk) pages are enumerated. If <i>FL</i> is -11 then only generic tape like pages (e.g. includes ADC) are enumerated.</dd> 
<dt><b>-F</b>, <b>--full</b></dt> 
<dd>this option is only used in two situations: with the Application client (AC) log page and with the <i>--ALL</i> option. Typically the AC log page has more than 16,000 bytes of user supplied data. Rather than print it all out, the default is to print out the first 64 bytes of data. When this option is given, the application client log pages is fully decoded. <br/> When both this option and the <i>--ALL</i> option are given, then this utility will exit with an error if the Supported log pages and subpages log page is not available.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>The default action is to decode known log page numbers (and subpage numbers) into text. When this option is used once, the response is output in hexadecimal. When used twice, each line of hex has the ASCII equivalent shown to the right. When used three times, the hex has no leading address nor trailing ASCII making it suitable to be placed in a file (or piped). That file might later be used by another invocation using the <i>--inhex=FN</i> option. <br/> A weaker form of this option, called <i>--undefined</i>, handles the formatting of hexadecimal output for fields that this utility is unable to decode.</dd> 
<dt><b>-i</b>, <b>--in</b>=<i>FN</i></dt> 
<dd>Same as <i>--inhex=FN</i> option. Kept for backward compatibility.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>This option may be used in two different contexts. One is with the <i>--select</i> to send a LOG SELECT command to the given <i>DEVICE</i>; see the LOG SELECT section below. <br/> The other context is with no <i>DEVICE</i> argument given in which case the contents of <i>FN</i> are decoded as if it were the response of a LOG SENSE command (i.e. one or more log page). For decoding, the page and subpage numbers are taken from <i>FN</i> while the peripheral device type is either generic (i.e. from SPC) or the value given by <i>--pdt=DT</i>. <br/> <i>FN</i> is treated as a file name (or '-' for stdin) which contains ASCII hexadecimal or binary representing a log page. The hexadecimal should be arranged as 1 or 2 digits representing a byte each of which is whitespace or comma separated. Anything from and including a hash mark to the end of line is ignored. If the <i>--raw</i> option is also given then <i>FN</i> is treated as binary.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>lists the names of the logs sense pages supported by this device. This is done by reading the &quot;supported log pages&quot; log page. When used once only log pages, but not subpages, are listed. When used twice the &quot;supported log pages and subpages&quot; log page is output. Some vendors do not list some log pages (e.g. those without any subpages) in the &quot;supported log pages and subpages&quot; log page. To get a full inventory, this option can be used three times (e.g. '-lll') and the output of the two log pages is merged. Even if the &quot;supported log pages and subpages&quot; log page is not supported using this option three times will yield a list from the &quot;supported log pages&quot; log page. In the absence of other options, the page/subpage names, but not their contents, are shown when this option is given. <br/> The '-lll' form may be useful with the <i>--ALL</i> option to show the contents of all pages referred to in either the &quot;supported log page&quot; or the &quot;supported log page and subpage&quot; log pages.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>sets the &quot;allocation length&quot; field in the LOG SENSE cdb. The is the maximum length in bytes that the response will be. Without this option (or <i>LEN</i> equal to 0) this utility first fetches the 4 byte response then does a second access with the length indicated in the first (4 byte) response. Negative values and 1 for <i>LEN</i> are not accepted. Responses can be quite large (e.g. the background scan results log page) and this option can be used to limit the amount of information returned. <br/> The default <i>LEN</i> is 65532 unless the <i>--in=FN</i> option is given; in that case the default is 262144 .</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>decode some log pages into 'name=value' entries, one per line. The name contains no space and may be abbreviated and the value is decimal unless prefixed by '0x'. Nesting is indicated by leading spaces. This form is meant to be relatively easy to parse. <br/> This option is superseded by the <i>--json[=JO]</i> option. If both are given then this option is ignored.</dd> 
<dt><b>-x</b>, <b>--no_inq</b></dt> 
<dd>suppresses the output of information obtained from an initial call to the INQUIRY command for the standard response. The default (assuming some other options that suppress this output are also not given) is to output several device identification strings. <br/> If this option is given twice (or more) then no INQUIRY command is sent hence there will be no device identification string output either. Also the peripheral device type (PDT) field will not be obtained so this utility will not be able to differentiate between some log pages that are device dependent. The utility will assume a PDT of 0 (i.e. a disk) unless the <i>--pdt=DT</i> option is given.</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>Switch to older style options. Please use as first option.</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>PG</i></dt> 
<dd>log page name/number to access. <i>PG</i> is either an acronym, a page number, or a page, subpage number pair. Available acronyms can be listed with the <i>--enumerate</i> option. Page (0 to 63) and subpage (0 to 255) numbers are comma separated. They are decimal unless a hexadecimal indication is given. A hexadecimal number can be specified by a leading &quot;0x&quot; or a trailing &quot;h&quot;. <br/> A few acronyms specify a range of subpage values in which case the acronym may be followed by a comma then a subpage number. This method can also be used to fetch the Supported subpages log page (e.g. --page=temp,0xff).</dd> 
<dt><b>-P</b>, <b>--paramp</b>=<i>PP</i></dt> 
<dd><i>PP</i> is the parameter pointer value to place in a field of that name in the LOG SENSE cdb. A number in the range 0 to 65535 (0x0 to 0xffff) is expected. When a value greater than 0 is given the <i>--ppc</i> option should be selected. The default value is 0. <br/> For log pages that have parameter codes, the <i>DEVICE</i> should return only parameters code equal to <i>PP</i> or higher in its response.</dd> 
<dt><b>-q</b>, <b>--pcb</b></dt> 
<dd>show Parameter Control Byte settings (only relevant when log parameters being output in ASCII). This byte includes the DU and TSD bits plus the 'Format and linking' field (2 bits wide).</dd> 
<dt><b>-D</b>, <b>--pdt</b>=<i>DT</i></dt> 
<dd><i>DT</i> is the peripheral device type (PDT) that is used when it is not available from the <i>DEVICE</i>. There are several cases: when the <i>DEVICE</i> is not given (e.g. when the <i>--inhex=FN</i> or <i>--enumerate</i> option is given) and when <i>DEVICE</i> is and is coupled with the <i>--no_inq</i> option. That stops this utility sending the SCSI INQUIRY command which is where this utility usually finds the PDT associated log pages being decoded. <br/> Numerical values between -1 and 31 (inclusive) may be used where -1 implies what is in SPC. SCSI Primary Commands (SPC) are common to all SCSI devices. Names like 'tape', 'disk' and 'processor' may also be given for <i>DT</i>. The default is 0 or 'disk' for SBC (and the associated standard acronym may also be given which is 'sbc' in this case).</dd> 
<dt><b>-Q</b>, <b>--ppc</b></dt> 
<dd>sets the Parameter Pointer Control (PPC) bit in the LOG SENSE cdb. Default is 0 (i.e. cleared). This bit was made obsolete in SPC-4 revision 18.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output the response in binary to stdout. Error messages and warnings are output to stderr. <br/> This option may also be given together with <i>--in=FN</i> in which case the contents of <i>FN</i> are interpreted as binary data (and the response is decoded as normal, not dumped as binary).</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default action is to try and open <i>DEVICE</i> read-write then if that fails try to open again with read-only. However when a read-write open succeeds there may still be unwanted actions on the close (e.g. some OSes try to do a SYNCHRONIZE CACHE command). So this option forces a read-only open on <i>DEVICE</i> and if it fails, this utility will exit. Note that options like <i>--select</i> most likely need a read-write open.</dd> 
<dt><b>-R</b>, <b>--reset</b></dt> 
<dd>use SCSI LOG SELECT command (with the PCR bit set) to reset the all log pages (or the given page). Exactly what is reset depends on the accompanying SP bit (i.e. <i>--sp</i> option which defaults to 0) and the <i>PC</i> (&quot;page control&quot;) value (which defaults to 1). Supplying this option implies the <i>--select</i> option as well. This option seems to clear error counter log pages but leaves pages like self-test results, start-stop cycle counter and temperature log pages unaffected. This option may be required to clear log pages if a counter reaches its maximum value since the log page in which the counter is found will remain &quot;stuck&quot; at its maximum value until some user interaction (e.g. calling sg_logs with this option).</dd> 
<dt><b>-S</b>, <b>--select</b></dt> 
<dd>use a LOG SELECT command. The default action (i.e. when neither this option nor <i>--reset</i> is given) is to do a LOG SENSE command. See the LOG SELECT section.</dd> 
<dt><b>-s</b>, <b>--sp</b></dt> 
<dd>sets the Saving Parameters (SP) bit. Default is 0 (i.e. cleared). When set this instructs the device to store the current log page parameters (as indicated by the DS and TSD parameter codes) in some non-volatile location. Hence the log parameters will be preserved across power cycles. This option is typically not needed, especially if the GLTSD flag is clear in the control mode page which causes the <i>DEVICE</i> to periodically save all saveable log parameters to non-volatile storage.</dd> 
<dt><b>-t</b>, <b>--temperature</b></dt> 
<dd>outputs the temperature. First looks in the temperature log page and if that is not available tries the Informational Exceptions log page which may also have the current temperature (especially on older disks).</dd> 
<dt><b>-T</b>, <b>--transport</b></dt> 
<dd>outputs the transport ('Protocol specific port') log page. Equivalent to setting '--page=18h'.</dd> 
<dt><b>-u</b>, <b>--undefined</b></dt> 
<dd>to see fields decoded, the <i>--hex</i> option cannot be used. However some fields are not defined in the T10 documents and in that case they are output in hex. This option controls the format of 'undefined' fields when they output in hex. Multiple uses of this option has the same sense as the <i>--hex</i> option. For example '-uu' will output undefined fields in hexadecimal with an ASCII rendering to the right of each line.</dd> 
<dt><b>-M</b>, <b>--vendor</b>=<i>VP</i></dt> 
<dd>where <i>VP</i> is a vendor/manufacturer (e.g. &quot;sea&quot; for Seagate) or product (group) acronym (e.g. &quot;lto5&quot; for the 5th generation LTO (tape) consortium). Either the whole log page is vendor specific (e.g. page numbers 0x30 to 0x3f) or part of a T10 defined log page is vendor specific. For example SPC-5 defines parameter code 0x0 of page 0x2f (the Informational Exceptions log page) and states that the remaining parameter codes (i.e. 0x1 to 0xffff) are vendor specific. Using a <i>VP</i> of &quot;xxx&quot; will list the available acronyms. <br/> If this option is used with <i>--page=PG</i> and <i>PG</i> is an acronym then this option is ignored. If <i>PG</i> is a number (e.g. 0xc0) then <i>VP</i> is used to choose the which vendor specific page (e.g. sharing page number 0xc0) to decode.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level of verbosity. When used with <i>--enumerate</i>, in the list of known log page names, those that have no associated decode logic are followed by &quot;[hex only]&quot;.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print out version string then exit.</dd>
</dl> <h2>LOG SELECT</h2>
<p>The SCSI LOG SELECT command can be used to reset certain parameters to vendor specific defaults, save them to non-volatile storage (i.e. the media), or supply new page contents. This command has changed between SPC-3 and SPC-4 with the addition of the Page and Subpage Code fields which can only be non zero when the Parameter list length is zero.</p>
<p>The <i>--select</i> (or <i>--reset</i>) option is required to issue a LOG SELECT command. If the <i>--in=FN</i> option is not given (or <i>FN</i> is effectively empty) then the Parameter list length field is set to zero. If the <i>--in=FN</i> option is is given then its decoded data is placed in the data-out buffer and its length in bytes is placed in the Parameter list length field.</p>
<p>Other options that are active with the LOG SELECT command are <i>--control=PC</i>, <i>--reset</i> (which sets the PCR bit) and <i>--sp</i>.</p> <h2>APPLICATION CLIENT</h2>
<p>This is the name of a log page that acts as a container for data provided by the user. An application client is a SCSI term for the program that issues commands to a SCSI initiator (often known as a Host Bus Adapter (HBA)). So, for example, this utility is a SCSI application client.</p>
<p>The Application Client log page has 64 log parameters with parameters codes 0 to 63. Each can hold 252 bytes of user binary data. That 252 bytes (or less) of user data, with a 4 byte prefix (for a total of 256 bytes) can be provided with the <i>--in=FN</i> option. A typical prefix would be '0,n,83,fc'. The &quot;n&quot; is the parameter code in hex so the last log parameter would be '0,3f,83,fc'. That log parameter could be read back at some later time with '--page=0xf --filter=0x&lt;n&gt;'.</p> <h2>INHEX INSTEAD OF DEVICE</h2>
<p>This section applies when the <i>--inhex=FN</i> option is used and there is no <i>DEVICE</i> argument. This can be viewed as a replay facility where the <i>FN</i> file was created by a prior invocation of this utility, most likely with the '-HHHHH' option, with command line output redirection used to create <i>FN</i>.</p>
<p>If the <i>--all</i> option is given once then all pages (but not subpages) found in <i>FN</i> will be decoded, or output in hex if this utility is unable to decode some of them. If the <i>--all</i> option is given two or more times then all pages and subpages found in <i>FN</i> will be decoded. In both cases pages are decoded in the order they are found in <i>FN</i>.</p>
<p>Next, if the <i>--page=PG</i>] option is given, then <i>FN</i> is searched for a match on <i>PG</i> and, if found, that log (sub)page is decoded. If the <i>--list</i> option is given once, then the Supported log pages log page [0x0,0x0] is decoded, if present. If the <i>--list</i> option is given two or more times, then the Supported Log Pages and Subpages log page [0x0,0xff] is decoded, if present.</p>
<p>If none of the above selection options are given, then this utility will attempt to decode the first log page found in <i>FN</i>. If there are more log pages following the first one in <i>FN</i> then they are ignored.</p> <h2>NOTES</h2>
<p>This utility will usually do a double fetch of log pages with the SCSI LOG SENSE command. The first fetch requests a 4 byte response (i.e. place 4 in the &quot;allocation length&quot; field in the cdb). From that response it can calculate the actual length of the response which is what it asks for on the second fetch. This is typical practice in SCSI and guaranteed to work in the standards. However some older devices don't comply. For those devices using the <i>--maxlen=LEN</i> option will do a single fetch. A value of 252 should be a safe starting point.</p>
<p>Various log pages hold information error rates, device temperature, start stop cycles since the device was produced and the results of the last 20 self tests. Self tests can be initiated by the <a href="/docs/linux/man/8-sg_senddiag/">sg_senddiag</a>(8) utility. The smartmontools package provides much of the information found with sg_logs in a form suitable for monitoring the health of SCSI disks and tape drives.</p>
<p>The simplest way to find which log pages can be decoded by this utility is to use the <i>--enumerate</i> option. Some page names are known but there is no decode logic; such cases have &quot;[hex only]&quot; after the log page name when the <i>--verbose</i> option is given with <i>--enumerate</i>.</p>
<p>Vendors are specifically permitted by the SPC-6 to _not_ report all pages and subpages supported by a device. That weakens the usefulness of the pages that report a list of supported pages and subpages. One guarantee which is given is that the pages reported shall be in ascending order.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_logs is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>OLDER COMMAND LINE OPTIONS</h2>
<p>The options in this section were the only ones available prior to sg3_utils version 1.23 . Since then this utility defaults to the newer command line options which can be overridden by using <i>--old</i> (or <i>-O</i>) as the first option. See the ENVIRONMENT VARIABLES section for another way to force the use of these older command line options.</p>
<p>Options with arguments or with two or more letters can have an extra '-' prepended. For example: both '-pcb' and '--pcb' are acceptable.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>outputs all the log pages supported by the <i>DEVICE</i>. Equivalent to <i>--all</i> in the main description.</dd> 
<dt><b>-A</b></dt> 
<dd>outputs all the log pages and subpages supported by the <i>DEVICE</i>. Equivalent to <i>--ALL</i> in the main description.</dd> 
<dt><b>-c</b>=<i>PC</i></dt> 
<dd>Equivalent to <i>--control=PC</i> in the main description.</dd> 
<dt><b>-D</b>=<i>DT</i></dt> 
<dd>Equivalent to <i>--pdt=DT</i> in the main description.</dd> 
<dt><b>-e</b></dt> 
<dd>enumerate internal tables to show information about known log pages. Equivalent to <i>--enumerate</i> in the main description.</dd> 
<dt><b>-E</b></dt> 
<dd>Equivalent to <i>--exclude</i> in the main description.</dd> 
<dt><b>-h</b></dt> 
<dd>suppresses decoding of known log sense pages and prints out the response in hex instead.</dd> 
<dt><b>-i</b>=<i>FN</i></dt> 
<dd><i>FN</i> is treated as a file name (or '-' for stdin) which contains ASCII hexadecimal representing a log page that will be sent as parameter data of a LOG SELECT command. See the LOG SELECT section.</dd> 
<dt><b>-H</b></dt> 
<dd>same action as '-h' in this section and equivalent to <i>--hex</i> in the main description.</dd> 
<dt><b>-l</b></dt> 
<dd>lists the names of all logs sense pages supported by this <i>DEVICE</i>. Equivalent to <i>--list</i> in the main description.</dd> 
<dt><b>-L</b></dt> 
<dd>lists the names of all logs sense pages and subpages supported by this <i>DEVICE</i>. Equivalent to '--list --list' in the main description.</dd> 
<dt><b>-m</b>=<i>LEN</i></dt> 
<dd>request only <i>LEN</i> bytes of response data. Default is 0 which is interpreted as all that is available. <i>LEN</i> is decimal unless it has a leading '0x' or trailing 'h'. Equivalent to <i>--maxlen=LEN</i> in the main description.</dd> 
<dt><b>-M</b>=<i>VP</i></dt> 
<dd>Equivalent to <i>--vendor=VP</i> in the main description.</dd> 
<dt><b>-n</b></dt> 
<dd>Equivalent to <i>--name</i> in the main description.</dd> 
<dt><b>-N</b>, <b>--new</b></dt> 
<dd>Switch to the newer style options.</dd> 
<dt><b>-p</b>=<i>PG</i></dt> 
<dd>log page code to access. <i>PG</i> is either an acronym, a page number, or a page, subpage pair. Available acronyms can be listed with the <i>--enumerate</i> option. Page (0 to 3f) and subpage (0 to ff) numbers are comma separated. The numbers are assumed to be hexadecimal.</dd> 
<dt><b>-paramp</b>=<i>PP</i></dt> 
<dd><i>PP</i> is the parameter pointer value (in hex) to place in command. Should be a number between 0 and ffff inclusive.</dd> 
<dt><b>-pcb</b></dt> 
<dd>show Parameter Control Byte settings (only relevant when log parameters being output in ASCII).</dd> 
<dt><b>-ppc</b></dt> 
<dd>sets the Parameter Pointer Control (PPC) bit. Default is 0 (i.e. cleared).</dd> 
<dt><b>-r</b></dt> 
<dd>use SCSI LOG SELECT command (PCR bit set) to reset the all log pages (or the given page). Equivalent to <i>--reset</i> in the main description.</dd> 
<dt><b>-R</b></dt> 
<dd>Equivalent to <i>--readonly</i> in the main description.</dd> 
<dt><b>-select</b></dt> 
<dd>use a LOG SELECT command. Equivalent to <i>--select</i> in the main description.</dd> 
<dt><b>-sp</b></dt> 
<dd>sets the Saving Parameters (SP) bit. Default is 0 (i.e. cleared). Equivalent to <i>--sp</i> in the main description.</dd> 
<dt><b>-t</b></dt> 
<dd>outputs the temperature. Equivalent to <i>--temperature</i> in the main description.</dd> 
<dt><b>-T</b></dt> 
<dd>outputs the transport ('Protocol specific port') log page. Equivalent to <i>--transport</i> in the main description.</dd> 
<dt><b>-v</b></dt> 
<dd>increase level of verbosity.</dd> 
<dt><b>-V</b></dt> 
<dd>print out version string then exit.</dd> 
<dt><b>-x</b></dt> 
<dd>suppress the INQUIRY command. Equivalent to <i>--no_inq</i> in the main description.</dd> 
<dt><b>-?</b></dt> 
<dd>output usage message then exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since sg3_utils version 1.23 the environment variable SG3_UTILS_OLD_OPTS can be given. When it is present this utility will expect the older command line options. So the presence of this environment variable is equivalent to using <i>--old</i> (or <i>-O</i>) as the first command line option.</p> <h2>AUTHOR</h2>
<p>Written by Douglas Gilbert</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2023 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smartctl(smartmontools), <a href="/docs/linux/man/8-sg_senddiag/">sg_senddiag</a>(8)</b></p>
