---
title: "sg_modes(8)"
name: "sg_modes"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_modes/"
description: "sg_modes – reads mode pages with SCSI MODE SENSE command"
---

<p>sg_modes – reads mode pages with SCSI MODE SENSE command</p> <h2>SYNOPSIS</h2>
<p>sg_modes [--all] [--ALL] [--control=PC] [--dbd] [--dbout] [--examine] [--flexible] [--help] [--hex] [--list] [--llbaa] [--maxlen=LEN] [--multiple] [--page=PG[,SPG]] [--raw] [-R] [--readwrite] [--six] [--verbose] [--version] [DEVICE]</p><p>sg_modes [-6] [-a] [-A] [-c=PC] [-d] [-D] [-e] [-f] [-h] [-H] [-l] [-L] [-m=LEN] [-M] [-p=PG[,SPG]] [-r] [-subp=SPG] [-v] [-V] [-w] [-?] [DEVICE]</p><h2>DESCRIPTION</h2>
<p>This utility sends a MODE SENSE SCSI command to the <i>DEVICE</i> and outputs the response. There is a 6 byte and 10 byte (cdb) variant of the MODE SENSE command, this utility defaults to the 10 byte variant. The SPC-4 standard (and the SPC-5 standard) stated that implementers should migrate away from the SCSI MODE SELECT(6) and MODE SENSE(6) commands in favour of the 10 byte variants (e.g. MODE SENSE(10)). In draft SPC-6 revision 7 the SCSI MODE SELECT(6) and MODE SENSE(6) commands have been removed.</p>
<p>This utility decodes mode page headers and block descriptors but outputs the contents of each mode page in hex. It also has no facility to change the mode page contents or block descriptor data. Mode page contents are decoded and can be changed with the <b>sdparm</b> utility.</p>
<p>This utility supports two command line syntaxes, the preferred one is shown first in the synopsis and explained in this section. A later section on the old command line syntax outlines the second group of options.</p>
<p>If no page is given (and <i>--list</i> is not selected) then <i>--all</i> is assumed. The <i>--all</i> option requests all mode pages (but not subpages) in a single response.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>output all the mode pages reported by the <i>DEVICE</i>. This is what the page code 63 (0x3f) is defined to do. When used once, mode subpages are not fetched. When used twice (e.g. '-aa'), all mode pages and subpages are requested which is equivalent to '--page=63,255'.</dd> 
<dt><b>-A</b>, <b>--ALL</b></dt> 
<dd>same meaning as using the <i>--all</i> option twice. That is, all mode pages and subpages are fetched. The default is to fetch all the mode pages but not mode subpages.</dd> 
<dt><b>-c</b>, <b>--control</b>=<i>PC</i></dt> 
<dd><i>PC</i> is the page control value. Up to four different versions of each page are held by the device: <br/> <b>0</b> : current values (i.e. those active at present) <br/> <b>1</b> : changeable values <br/> <b>2</b> : default values (i.e. the manufacturer's settings) <br/> <b>3</b> : saved values <br/> The changeable values are bit masks showing which fields could be changed with a MODE SELECT. The saved values will be re-instated the next time the device is power cycled or reset. If this option is not given then current values [0] are assumed.</dd> 
<dt><b>-d</b>, <b>--dbd</b></dt> 
<dd>disable block descriptors. By default, block descriptors (usually one (for disks) or none) are returned in a MODE SENSE response. This option sets the &quot;disable block descriptors&quot; (DBD) bit in the cdb which instructs the device not to return any block descriptors in its response. Older devices may not support this setting and may return an &quot;illegal request&quot; sense key; alternatively they may ignore it. Oddly the Reduced Block Command set (RBC) requires this bit set.</dd> 
<dt><b>-D</b>, <b>--dbout</b></dt> 
<dd>disable outputting block descriptors. Irrespective of whether block descriptors are present in the response or not, they are not output.</dd> 
<dt><b>-e</b>, <b>--examine</b></dt> 
<dd>if the <i>--page=PG[,SPG]</i> option is not given, examine each mode page in the range 0 through to 62 (inclusive). If the <i>--page=PG[,SPG]</i> option is give, then all subpages whose page code is <i>PN</i> are examined (subpages 0 through 254 (inclusive)). If some response is given then print out the mode (sub)page name or number (in hex) if the name is not known. <br/> The sdparm utility which lists mode and VPD pages also has a <b>--examine</b> option will similar functionility.</dd> 
<dt><b>-f</b>, <b>--flexible</b></dt> 
<dd>Some devices, bridges and/or drivers attempt crude translations between MODE SENSE 6 and 10 byte commands without correcting the response. This will cause the response to be mis-interpreted (usually with an error saying the response is malformed). With this option, the length of the response is checked, and if it looks wrong, the response is then decoded as if the other mode sense (cdb length) was sent.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>Since this utility shows the structure of a MODE SENSE command response (i.e. its parameter header, zero or more block descriptors followed by zero or more mode pages) but outputs most of the contents of the response in hexadecimal. When this option is used once, the only difference is that the mode page name, if known, is followed by it page number (and subpage number) bracketed in hex. <br/> When this option is given twice, then each line of hex output has an ASCII rendering of that hex place at the end of each line. When this option is given three times, then the hexadimal address, shown at the start of each hexadecimal line is dropped, there is no ASCII rendering of hex, and all test lines are removed. This leaves simple hex that is parsable that represents the MODE SENSE command response. The component parts of that response are put on separate line. <br/> When the option is given four or more times (recommended for a parsable form), the ASCII informational lines are back, but they all start with &quot;#&quot; which a parser needs to ignore. The output is sent to stdout while any error messages or warning are sent to stderr. So simple Unix command line redirection of stdout to a file (done with '&gt;' in most Unix shells) should be sufficient to capture the output. As noted above, the sdparm utility can be used to decode that hex file later with its '--inhex=FN' option.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>lists all common page and subpage codes and their names that are found in the command set that matches the peripheral type of the given <i>DEVICE</i>. If no <i>DEVICE</i> and no <i>--page=PG</i> is given then the common page and subpage codes and their names are listed for SBC (e.g. a disk). If no <i>DEVICE</i> is given and a <i>--page=PG</i> is given then the common page and subpage codes and their names are listed for the command set whose peripheral device type matches the value given to <i>PG</i>. For example 'sg_mode --list --page=1' lists the command mode pages and subpages for tape devices. Additionally if a sub_page_code is given then it is interpreted as a transport identifier and command transport specific mode page codes and their names are listed following the main mode page list. Other options are ignored.</dd> 
<dt><b>-L</b>, <b>--llbaa</b></dt> 
<dd>set the Long LBA Accepted (LLBAA) bit in the MODE SENSE (10) cdb. This bit is not defined in the MODE SENSE (6) cdb so setting the '-L' and '--six' options is reported as an error. When set the <i>DEVICE</i> may respond with 16 byte block descriptors as indicated by the 'LongLBA' field in the response. In most cases setting this option is not needed.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>The <i>LEN</i> argument is the maximum response length in bytes. It is the 'allocation length' field in the cdb. When not given (or <i>LEN</i> is zero) then the allocation length field is set to 4096 for MODE SENSE (10) or 252 for MODE SENSE (6). The <i>LEN</i> argument must be non-negative and no greater than 65535 for MODE SENSE (10) and not greater than 255 for MODE SENSE (6).</dd> 
<dt><b>-M</b>, <b>--multiple</b></dt> 
<dd>for each mode page (and mode subpage), fetch all available page controls. There may be up to four page controls as outlined in the <i>--control=PC</i> option. The mode parameter header, and block descriptors are output that same way as without this option. After the mode page name (and numbers) are output, there is a line with either current, changeable, default or saved page control on it followed by that page control in hex. <br/> If the <i>--control=PC</i> option is given, it is overridden by this option.</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>Switch to older style options. Please use as first option.</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>PG</i></dt> 
<dd>page code to fetch. The <i>PG</i> is assumed to be a decimal value unless prefixed by '0x' or has a trailing 'h'. It should be a value between 0 and 63 (inclusive). When not given and a default is required then a value of 63 (0x3f), which fetches all mode pages, is used. <br/> Alternatively an acronym for the mode page can be given. The available acronyms can be listed out with the <i>--page=xxx</i> option. They are almost the same as the acronyms used for mode pages in the sdparm utility.</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>PG,SPG</i></dt> 
<dd>page code and subpage code values to fetch. Both arguments are assumed to be decimal unless flagged as hexadecimal. The page code should be between 0 and 63 inclusive. The subpage code should be between 0 and 255 inclusive. The default value for the subpage code is 0.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output the response in binary to stdout. Error messages and warnings, if any, are sent to stderr. When this option is used twice (e.g. '-rr') then has the same action as '-R'</dd> 
<dt><b>-R</b></dt> 
<dd>output the selected mode page to stdout a byte per line. Each line contains two hexadecimal digits (e.g. &quot;3e&quot;). Useful as input (after editing) to the <a href="/docs/linux/man/8-sg_wr_mode/">sg_wr_mode</a>(8) utility.</dd> 
<dt><b>-w</b>, <b>--readwrite</b></dt> 
<dd>open <i>DEVICE</i> in &quot;read-write&quot; mode. Default is to open it in read-only mode.</dd> 
<dt><b>-6</b>, <b>-s</b>, <b>--six</b></dt> 
<dd>by default this utility sends a 10 byte MODE SENSE command to the <i>DEVICE</i>. However some SCSI devices only support 6 byte MODE SENSE commands (e.g. SCSI-2 tape drives). This parameter forces the use of 6 byte MODE SENSE commands.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print out version string then exit.</dd>
</dl> <h2>NOTES</h2>
<p>If the normal sg_modes utility fails with &quot;illegal command operation code&quot; then try the '--six' (or '-6') option.</p>
<p>This utility performs a SCSI INQUIRY command to determine the peripheral type of the device (e.g. 0 -&gt; Direct Access Device (disk)) prior to sending a MODE SENSE command. This helps in decoding the block descriptor and mode pages.</p>
<p>This utility opens <i>DEVICE</i> in read-only mode (e.g. in Unix, with the O_RDONLY flag) by default. It will open <i>DEVICE</i> in read-write mode if the <i>--readwrite</i> option is given.</p>
<p>In the 2.4 series of Linux kernels the <i>DEVICE</i> must be a SCSI generic (sg) device. In the 2.6 series block devices (e.g. SCSI disks and DVD drives) can also be specified. For example &quot;sg_modes -a /dev/sda&quot; will work in the 2.6 series kernels.</p>
<p>There is no JSON output from this utility because its primary output is mode pages in hexadecimal. So apart from the mode page name and its structure, nothing is decoded. The sdparm utility does decode mode page contents and it does support JSON output.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_modes is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>OLDER COMMAND LINE OPTIONS</h2>
<p>The options in this section were the only ones available prior to sg3_utils version 1.23 . Since then this utility defaults to the newer command line options which can be overridden by using <i>--old</i> (or <i>-O</i>) as the first option. See the ENVIRONMENT VARIABLES section for another way to force the use of these older command line options.</p>
<dl> 
<dt><b>-6</b></dt> 
<dd>by default this utility sends a 10 byte MODE SENSE command to the <i>DEVICE</i>. This parameter forces the use of 6 byte MODE SENSE commands. See <i>--six</i> in the main description.</dd> 
<dt><b>-a</b></dt> 
<dd>see <i>--all</i> in the main description.</dd> 
<dt><b>-A</b></dt> 
<dd>output all the mode pages and subpages supported by the <i>DEVICE</i>. Same as '--all --all' in the new syntax.</dd> 
<dt><b>-c</b>=<i>PC</i></dt> 
<dd><i>PC</i> is the page control value. See <b>--control</b>=<i>PC</i> in the main description.</dd> 
<dt><b>-d</b></dt> 
<dd>see <b>--dbd</b> in the main description.</dd> 
<dt><b>-D</b></dt> 
<dd>see <b>--dbout</b> in the main description.</dd> 
<dt><b>-e</b></dt> 
<dd>see <b>--examine</b> in the main description.</dd> 
<dt><b>-f</b></dt> 
<dd>see <b>--flexible</b> in the main description.</dd> 
<dt><b>-h</b></dt> 
<dd>The default action is to decode known mode page numbers (and subpage numbers) into text. With this option mode page numbers (and subpage numbers) are output in hexadecimal.</dd> 
<dt><b>-H</b></dt> 
<dd>same action as the '-h' option.</dd> 
<dt><b>-l</b></dt> 
<dd>see <b>--list</b> in the main description.</dd> 
<dt><b>-L</b></dt> 
<dd>see <b>--llbaa</b> in the main description.</dd> 
<dt><b>-N</b>, <b>--new</b></dt> 
<dd>Switch to the newer style options.</dd> 
<dt><b>-m</b>=<i>LEN</i></dt> 
<dd>see <b>--maxlen</b>=<i>LEN</i> in the main description.</dd> 
<dt><b>-M</b></dt> 
<dd>see <b>--multiple</b> in the main description.</dd> 
<dt><b>-p</b>=<i>PG</i></dt> 
<dd><i>PG</i> is page code to fetch. Should be a hexadecimal number between 0 and 3f inclusive (0 to 63 decimal). The default value when required is 3f (fetch all mode pages). Note that an acronym for the page and/or subpage values is not accepted in this older format (because any acronym starting with the letters 'a' to 'f' is ambiguous; it could either be a hex number or an acronym).</dd> 
<dt><b>-p</b>=<i>PG,SPG</i></dt> 
<dd>page code and subpage code values to fetch. The page code should be a hexadecimal number between 0 and 3f inclusive. The subpage code should be a hexadecimal number between 0 and ff inclusive. The default value for the subpage code is 0.</dd> 
<dt><b>-r</b></dt> 
<dd>output the selected mode page to stdout a byte per line. Each line contains two hexadecimal digits (e.g. &quot;3e&quot;). Useful as input (after editing) to the <a href="/docs/linux/man/8-sg_wr_mode/">sg_wr_mode</a>(8) utility.</dd> 
<dt><b>-subp</b>=<i>SPG</i></dt> 
<dd>sub page code to fetch. Should be a hexadecimal number between 0 and 0xff inclusive. The default value is 0.</dd> 
<dt><b>-v</b></dt> 
<dd>increase verbosity of output.</dd> 
<dt><b>-V</b></dt> 
<dd>print out version string then exit.</dd> 
<dt><b>-w</b></dt> 
<dd>see <b>--readwrite</b> in the main description.</dd> 
<dt><b>-?</b></dt> 
<dd>output usage message then exit. Ignore all other parameters.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since sg3_utils version 1.23 the environment variable SG3_UTILS_OLD_OPTS can be given. When it is present this utility will expect the older command line options. So the presence of this environment variable is equivalent to using <i>--old</i> (or <i>-O</i>) as the first command line option.</p> <h2>EXAMPLES</h2>
<p>All mode pages, but not mode subpages, can be dumped in hex to a file like this:</p>
<p> <br/> # sg_modes -a -HHHH /dev/sdb &gt; modes_sdeb.hex</p>
<p>If there are any errors then they are sent to stderr so they will appear on the console and not within the modes_sdeb.hex file. Nonetheless the contents of modes_sdeb.hex may not be useful if an error has occurred.</p>
<p>The '-HHHH' option produces hex output with comment lines starting with a '#' character. Each comment describes the following block. If all is well, the modes_sdeb.hex file will be suitable for the sdparm utility to decode:</p>
<p> <br/> # sdparm -a --inhex=modes_sdeb.hex</p>
<p>See the <a href="/docs/linux/man/8-sdparm/">sdparm</a>(8) manpage for further information. <br/> To dump both mode pages and subpages, use this invocation:</p>
<p> <br/> # sg_modes -aa -HHHH /dev/sdb &gt; modes_sdeb.hex</p>
<p>No change is needed in the associated sdparm call. There is some example output in the inhex directory in the sg3_utils package, in a file called: modes_sdeb.hex . The file was produced by using this utility on the scsi_debug driver in Linux.</p>
<p>Each mode page (and subpage) has up to four 'page controls': current, changeable, default and saved. The last three may or may not be supported by the device. All available page controls for all mode pages and subpages can be placed in a hex file with this invocation:</p>
<p> <br/> # sg_modes -aa -M -HHHH /dev/sdb &gt; modes_mm_sdeb.hex</p>
<p>Again, no change is needed in the associated sdparm call. There is some example output in the inhex directory in the sg3_utils package, in a file called: modes_mm_sdeb.hex .</p> <h2>AUTHOR</h2>
<p>Written by Douglas Gilbert</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2023 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sdparm/">sdparm</a>(8), <a href="/docs/linux/man/8-sg_wr_mode/">sg_wr_mode</a>(8), <a href="/docs/linux/man/8-sginfo/">sginfo</a>(8),</b> <b>sgmode(scsirastools), scsiinfo(net), scu(net),</b> <b>seatools(seagate)</b></p>
<p>All these utilities offer some facility to change mode page (or block descriptor) parameters.</p>
