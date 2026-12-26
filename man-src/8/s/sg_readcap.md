---
title: "sg_readcap(8)"
name: "sg_readcap"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_readcap/"
description: "sg_readcap – send SCSI READ CAPACITY command"
---

<p>sg_readcap – send SCSI READ CAPACITY command</p> <h2>SYNOPSIS</h2>
<p>sg_readcap [--10] [--16] [--brief] [--help] [--hex] [--inhex=FN] [--json[=JO]] [--js-file=JFN] [--lba=LBA] [--long] [--pmi] [--raw] [--readonly] [--verbose] [--version] [--zbc] DEVICE</p><p>sg_readcap [-16] [-b] [-h] [-H] [-lba=LBA] [-pmi] [-r] [-R] [-v] [-V] [-z] DEVICE</p><h2>DESCRIPTION</h2>
<p>The normal action of the SCSI READ CAPACITY command is to fetch the number of blocks (and block size) from the <i>DEVICE</i>.</p>
<p>The SCSI READ CAPACITY command (both 10 and 16 byte cdbs) actually yield the block address of the last block and the block size. The number of blocks is thus one plus the block address of the last block (as blocks are counted origin zero (i.e. starting at block zero)). This is the source of many &quot;off by one&quot; errors.</p>
<p>The READ CAPACITY(16) response provides additional information not found in the READ CAPACITY(10) response. This includes protection and logical block provisioning information, plus the number of logical blocks per physical block. So even though the media size may not exceed what READ CAPACITY(10) can show, it may still be useful to examine the response to READ CAPACITY(16). Sadly there are horrible SCSI command set implementations in the wild that crash when the READ CAPACITY(16) command is sent to them.</p>
<p>Device capacity is the product of the number of blocks by the block size. This utility outputs this figure in bytes, MiB (1048576 bytes per MiB), GB (1000000000 bytes per GB) and, if large enough, TB (1000 GB).</p>
<p>If sg_readcap is called without the <i>--long</i> option then the 10 byte cdb version (i.e. READ CAPACITY (10)) is sent to the <i>DEVICE</i>. If the number of blocks in the response is reported as 0xffffffff (i.e. (2**32 - 1) ) and the <i>--hex</i> option has not been given, then READ CAPACITY (16) is called and its response is output.</p>
<p>This utility supports two command line syntaxes, the preferred one is shown first in the synopsis and explained in this section. A later section on the old command line syntax outlines the second group of options.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well. The options are arranged in alphabetical order based on the long option name.</p>
<dl> 
<dt><b>--10</b></dt> 
<dd>Use the 10 byte cdb variant of the READ CAPACITY command. This is currently the default action of this utility. That default may change to the 16 byte variant, especially if T10 deprecates the 10 byte variant.</dd> 
<dt><b>--16</b></dt> 
<dd>Use the 16 byte cdb variant of the READ CAPACITY command. See the '--long' option. <b>-b</b>, <b>--brief</b> outputs two hex numbers (prefixed with '0x' and space separated) to stdout. The first number is the maximum number of blocks on the device (which is one plus the lba of the last accessible block). The second number is the size in bytes of each block. If the operation fails then &quot;0x0 0x0&quot; is written to stdout.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response to the READ CAPACITY command (either the 10 or 16 byte cdb variant) in ASCII hexadecimal on stdout. Each line starts with a hexadecimal address or index, starting at 0. If this option is given twice, and ASCII rendering of the 16 bytes on each line is appended to the right hand side of each line. <br/> If this option is given three times then 16 bytes of ASCII hexadecimal are output in each line with no leading address nor ASCII rendering to the right. This output is suitable for importing into a later invocation of this utility with the file containing the hex given to the <i>--inhex=FN</i> option. When given four (or more times) this option adds a comment line (starting with '#') describing the command that caused the output.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>where <i>FN</i> is a file name whose contents are assumed to be ASCII hexadecimal. If <i>DEVICE</i> is also given then <i>DEVICE</i> is ignored, a warning is issued and the utility continues, decoding the file named <i>FN</i>. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If the <i>--raw</i> option is also given then the contents of <i>FN</i> are treated as binary.</dd> 
<dt><b>-j</b>[=<i>JO</i>], <b>--json</b>[=<i>JO</i>]</dt> 
<dd>output is in JSON format instead of plain text form. Note that arguments to the short and long form are themselves optional and if present start with &quot;=&quot; and no whitespace is permitted around that &quot;=&quot;. <br/> See sg3_utils_json manpage or use '?' for <i>JO</i> to get a summary.</dd> 
<dt><b>-J</b>, <b>--js-file</b>=<i>JFN</i></dt> 
<dd>output is in JSON format and it is sent to a file named <i>JFN</i>. If that file exists then it is truncated. By default, the JSON output is sent to stdout. <br/> When this option is given, the <i>--json[=JO]</i> option is implied and need not be given. The <i>--json[=JO]</i> option may still be needed to set the <i>JO</i> parameter to non-default values.</dd> 
<dt><b>-L</b>, <b>--lba</b>=<i>LBA</i></dt> 
<dd>used in conjunction with <i>--pmi</i> option. This variant of READ CAPACITY will yield the last block address after <i>LBA</i> prior to a delay. For a disk, given a <i>LBA</i> it yields the highest numbered block on the same cylinder (i.e. before the heads need to move). <i>LBA</i> is assumed to be decimal unless prefixed by &quot;0x&quot; or it has a trailing &quot;h&quot;. Defaults to 0. This option was made obsolete in SBC-3 revision 26.</dd> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Use the 16 byte cdb variant of the READ CAPACITY command. The default action is to use the 10 byte cdb variant which limits the maximum block address to (2**32 - 2). When a 10 byte cdb READ CAPACITY command is used on a device whose size is too large then a last block address of 0xffffffff is returned (if the device complies with SBC-2 or later).</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>Switch to older style options. Please use as first option.</dd> 
<dt><b>-p</b>, <b>--pmi</b></dt> 
<dd>partial medium indicator: for finding the next block address prior to some delay (e.g. head movement). In the absence of this option, the total number of blocks and the block size of the device are output. Used in conjunction with the <i>--lba=LBA</i> option. This option was made obsolete in SBC-3 revision 26.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary to stdout.</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default for READ CAPACITY(16) is to open it read-write. The default for READ CAPACITY(10) is to open it read-only so this option does not change anything for this case.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>outputs version string then exits.</dd> 
<dt><b>-z</b>, <b>--zbc</b></dt> 
<dd>additionally prints out the extra ZBC field (RC_BASIS) in the READ CAPACITY response. Using the option implicitly sets the <i>--16</i> option.</dd>
</dl> <h2>NOTES</h2>
<p>The response to READ CAPACITY(16) contains a LBPRZ bit in the SBC-3 standard (ANSI INCITS 514-2014). There was also a LBPRZ bit with the same meaning in the Logical block provisioning VPD page (0xb2). Then somewhat confusingly T10 expanded the LBPRZ bit to a 3 bit field in SBC-4 draft revision 7, but only in the LB provisioning VPD page. The reason for the expansion was to report a new &quot;provisioning initialization pattern&quot; state (when an unmapped logical block is read). The new state has been assigned LBPRZ=2 in the VPD page and it re-uses LBPRZ=0 in the READ CAPACITY(16) response. LBPRZ=1 retains the same meaning for both variants, namely that a block of zeroes will be returned when an unmapped logical block is read.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_readcap is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>OLDER COMMAND LINE OPTIONS</h2>
<p>The options in this section were the only ones available prior to sg3_utils version 1.23 . Since then this utility defaults to the newer command line options which can be overridden by using <i>--old</i> (or <i>-O</i>) as the first option. See the ENVIRONMENT VARIABLES section for another way to force the use of these older command line options.</p>
<dl> 
<dt><b>-16</b></dt> 
<dd>Use the 16 byte cdb variant of the READ CAPACITY command. Equivalent to <i>--long</i> in the main description.</dd> 
<dt><b>-b</b></dt> 
<dd>utility outputs two hex numbers (prefixed with '0x' and space separated) to stdout. The first number is the maximum number of blocks on the device (which is one plus the lba of the last accessible block). The second number is the size of each block. If the operation fails then &quot;0x0 0x0&quot; is written to stdout. Equivalent to <i>--brief</i> in the main description.</dd> 
<dt><b>-h</b></dt> 
<dd>output the usage message then exit. Giving the <i>-?</i> option also outputs the usage message then exits.</dd> 
<dt><b>-H</b></dt> 
<dd>output the response to the READ CAPACITY command (either the 10 or 16 byte cdb variant) in ASCII hexadecimal on stdout.</dd> 
<dt><b>-lba</b>=<i>LBA</i></dt> 
<dd>used in conjunction with <i>-pmi</i> option. This variant of READ CAPACITY will yield the last block address after <i>LBA</i> prior to a delay. Equivalent to <i>--lba=LBA</i> in the main description.</dd> 
<dt><b>-N</b>, <b>--new</b></dt> 
<dd>Switch to the newer style options.</dd> 
<dt><b>-pmi</b></dt> 
<dd>partial medium indicator: for finding the next block address prior to some delay (e.g. head movement). In the absence of this switch, the total number of blocks and the block size of the device are output. Equivalent to <i>--pmi</i> in the main description.</dd> 
<dt><b>-r</b></dt> 
<dd>output response in binary (to stdout).</dd> 
<dt><b>-R</b></dt> 
<dd>Equivalent to <i>--readonly</i> in the main description.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose: print out cdb of issued commands prior to execution. '-vv' and '-vvv' are also accepted yielding greater verbosity.</dd> 
<dt><b>-V</b></dt> 
<dd>outputs version string then exits.</dd> 
<dt><b>-z</b></dt> 
<dd>Equivalent to <i>--zbc</i> in the main description.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since sg3_utils version 1.23 the environment variable SG3_UTILS_OLD_OPTS can be given. When it is present this utility will expect the older command line options. So the presence of this environment variable is equivalent to using <i>--old</i> (or <i>-O</i>) as the first command line option.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2023 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_inq(sg3_utils)</b></p>
