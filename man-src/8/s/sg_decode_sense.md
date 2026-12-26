---
title: "sg_decode_sense(8)"
name: "sg_decode_sense"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_decode_sense/"
description: "sg_decode_sense – decode SCSI sense and related data"
---

<p>sg_decode_sense – decode SCSI sense and related data</p> <h2>SYNOPSIS</h2>
<pre><code>sg_decode_sense [--binary=BFN] [--cdb]
    [--err=ES] [--file=HFN] [--help] [--hex]
    [--inhex=HFN] [--ignore-first] [--json[=JO]]
    [--js-file=JFN] [--nodecode] [--nospace]
    [--status=SS] [--verbose] [--version]
    [--write=WFN] [H1 H2 H3 ...]</code></pre><h2>DESCRIPTION</h2>
<p>This utility takes SCSI sense data in binary or as a sequence of ASCII hexadecimal bytes and decodes it. The primary reference for the decoding is SPC-5 ANSI INCITS 502-2020 and the most recent draft SPC-6 revision 6 which can be found at https://www.t10.org and other locations on the internet.</p>
<p>SCSI sense data is often found in kernel log files as a result of something going wrong or may be an informative warning. It is often shown as a sequence of hexadecimal bytes, starting with 70, 71, 72, 73, f0 or f1. Sense data could be up to 252 bytes long but typically is much shorter than that, 18 bytes long is often seen and is usually associated with the older &quot;fixed&quot; format sense data.</p>
<p>The sense data can be provided on the command line or in a file. If given on the command line the sense data should be a sequence of hexadecimal bytes separated by space. Alternatively a file can be given with the contents in binary or ASCII hexadecimal bytes. The latter form can contain several lines each with none, one or more ASCII hexadecimal bytes separated by space (comma or tab). The hash symbol may appear and it and the rest of the line is ignored making it useful for comments.</p>
<p>If the <i>--cdb</i> option is given then rather than viewing the given hex arguments as sense data, it is viewed as a SCSI command descriptor block (CDB). In this case the command name is printed out. That name is based on the first hex byte given (know as the opcode) and optionally on another field called the &quot;service action&quot;.</p>
<p>Another alternate action is when the <i>--err=ES</i> is given. <i>ES</i> is assumed to be an &quot;exit status&quot; value between 0 and 255 from one of the utilities in this package. A descriptive string is printed. Other options are ignored apart from <i>--verbose</i>.</p>
<p>When the <i>--nodecode</i> option is given, this utility may be used to convert a binary file to hexadecimal or vice versa. The data converted does not need to be related to SCSI sense data nor CDBs.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--binary</b>=<i>BFN</i></dt> 
<dd>the data is read in binary from a file called <i>BFN</i>. The option cannot be given with <i>--file=HFN</i> or <i>--inhex=HFN</i> as they contradict. The data is assumed to be sense data unless the fI--nodecode is given.</dd> 
<dt><b>-c</b>, <b>--cdb</b></dt> 
<dd>treat the given string of hex arguments as bytes in a SCSI CDB and decode the command name.</dd> 
<dt><b>-e</b>, <b>--err</b>=<i>ES</i></dt> 
<dd><i>ES</i> should be an &quot;exit status&quot; value between 0 and 255 that is available from the shell (i.e. the utility's execution context) after the utility is finished. By default an indicative error message is printed to stdout; and if the <i>--verbose</i> option is given once (or an odd number of times) then the message is instead printed to stderr. If <i>--verbose</i> is given two or more times a longer form of the message is output. In all cases the message is less than 128 characters long with one trailing line feed. All other command line options and arguments are ignored.</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>HFN</i></dt> 
<dd>the sense data is read in ASCII hexadecimal from a file called <i>HFN</i>. The sense data should appear as a sequence of bytes separated by space, comma, tab, hyphen or newline. Everything from and including a hash symbol to the end of that line is ignored. If <i>--nospace</i> is set then no separator is required between the ASCII hexadecimal digits in <i>HFN</i> with bytes decoded from pairs of ASCII hexadecimal digits.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>this option is used once in conjunction with <i>--write=WFN</i> in order to change the output written to <i>WFN</i> to lines of ASCII hex bytes suitable for a C language compiler. Each line contains up to 16 bytes (e.g. a line starting with &quot;0x3b,0x07,0x00,0xff&quot;). <br/> In other cases (i.e. when <i>--write=WFN</i> is not given, or this option is given more than once) then the output is as described in the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) manpage. <br/> The combination of <i>--inhex=HFN</i> and this option used three times can be useful to converting hexadecimal bytes (e.g. hyphen separated) into a more regular form. The short option form is more convenient for invoking this option three times (e.g. '-HHH').</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>HFN</i></dt> 
<dd>same action as <i>--file=HFN</i>. This option was added for compatibility with other utilities in this package that have a <i>--inhex=</i> option.</dd> 
<dt><b>-I</b>, <b>--ignore-first</b></dt> 
<dd>many programs that output hex bytes (e.g. 'hexdump -C') have a running count (or index) in the first column of each line. This option ignores the first hexadecimal value on each line. This option has no effect if <i>--binary=BFN</i> or <i>--nospace</i> are given. Blank lines and any character from and after &quot;#&quot; on a line are ignored. Useful with the <i>--file=HFN</i> and <i>--nodecode</i> options.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-N</b>, <b>--nodecode</b></dt> 
<dd>Do not decode the given data as sense or a cdb. Useful when arbitrary data is given (e.g. when converting hex to binary or vice versa).</dd> 
<dt><b>-n</b>, <b>--nospace</b></dt> 
<dd>expect ASCII hexadecimal to be a string of hexadecimal digits with no spaces between them. Bytes are decoded by taking two hexadecimal digits at a time, so an even number of digits is expected. The string of hexadecimal digits may be on the command line (replacing &quot;H1 H2 H3&quot;) or spread across multiple lines the <i>HFN</i> given to <i>--file=</i>. On the command line, spaces (or other whitespace characters) between sequences of hexadecimal digits are ignored; the maximum command line hex string is 1023 characters long.</dd> 
<dt><b>-s</b>, <b>--status</b>=<i>SS</i></dt> 
<dd>where <i>SS</i> is a SCSI status byte value, given in hexadecimal. The SCSI status byte is related to, but distinct from, sense data.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the degree of verbosity (debug messages).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version string then exit.</dd> 
<dt><b>-w</b>, <b>--write</b>=<i>WFN</i></dt> 
<dd>writes the sense data out to a file called <i>WFN</i>. If necessary <i>WFN</i> is created. If <i>WFN</i> exists then it is truncated prior to writing the sense data to it. If the <i>--hex</i> option is also given then ASCII hex is written to <i>WFN</i> (see the <i>--hex</i> option description); otherwise binary is written to <i>WFN</i>. This option is a convenience and may be helpful in converting the ASCII hexadecimal representation of sense data (or anything else) into the equivalent binary or a compilable ASCII hex form.</dd>
</dl> <h2>NOTES</h2>
<p>Unlike most utilities in this package, this utility does not access a SCSI device (logical unit). This utility accesses a library associated with this package. Amongst other things the library decodes SCSI sense data.</p>
<p>The sg_raw utility takes a ASCII hexadecimal sequence representing a SCSI CDB. When sg_raw is given the '-vvv' option, it will attempt to decode the CDB name.</p>
<p>Using the option combination: &quot;<i>--inhex=HFN --nodecode --write=WFN</i>&quot; may be used to convert hexadecimal (as produced by this and other utilities in this package) to binary where the output file is <i>WFN</i>.</p>
<p>Unlike many other utilities there is no <i>--raw</i> option. However binary data can be input using the <i>--binary=BFN</i> option while binary data can be output using the <i>--write=WFN</i> option (in the absence of the <i>--hex</i> option).</p> <h2>EXAMPLES</h2>
<p>Sense data is often printed out in kernel logs and sometimes on the command line when verbose or debug flags are given. It will be at least 8 bytes long, often 18 bytes long but may be longer. A sense data string might look like this:</p>
<p>f0 00 03 00 00 12 34 0a 00 00 00 00 11 00 00 00 <br/> 00 00</p>
<p>Cut and paste it after the sg_decode_sense command:</p>
<p> <br/> sg_decode_sense f0 00 03 00 00 12 34 0a 00 00 00 00 11 00 00 00 00 00</p>
<p>and for this sense data the output should look like this:</p>
<p> <br/> Fixed format, current; Sense key: Medium Error <br/> Additional sense: Unrecovered read error <br/> Info fld=0x1234 [4660]</p>
<p>For a medium error the Info field is the logical block address (LBA) of the lowest numbered block that the associated SCSI command was not able to read (verify or write).</p>
<p>To convert arbitrary binary data to hex, suitable to be parsed by other sg3_utils utilities. The <i>--nodecode</i> option is used in this case:</p>
<p> <br/> sg_decode_sense -N -i vpd_zbdc.hex -w vpd_zbdc.bin</p>
<p>The '-HHH' will output hex to the console (stdout) in a form suitable for other utilities in this package to parse as input. And sg_decode_sense can also be used to convert from arbitrary hex to binary with:</p>
<p> <br/> sg_decode_sense -N -b vpd_zbdc.raw -HHH</p>
<p>Note that tools like hexdump and od place a counter (i.e. an index starting at 0) at the beginning of each line which is a pain when parsing hex. The '/-HHH' option(s) does not output that leading counter on each line.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_decode_sense is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2022 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_requests,sg_raw(sg3_utils)</b></p>
