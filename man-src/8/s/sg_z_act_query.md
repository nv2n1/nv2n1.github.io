---
title: "sg_z_act_query(8)"
name: "sg_z_act_query"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_z_act_query/"
description: "sg_z_act_query – send a SCSI ZONE ACTIVATE or ZONE QUERY command"
---

<p>sg_z_act_query – send a SCSI ZONE ACTIVATE or ZONE QUERY command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_z_act_query [--activate] [--all] [--force] [--help] [--hex] [--inhex=FN] [--maxlen=LEN] [--num=ZS] [--other=ZDID] [--query] [--raw] [--verbose] [--version] [--zone=ID] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI ZONE ACTIVATE or ZONE QUERY command to the <i>DEVICE</i>. If the <i>--activate</i> option is not given, then a ZONE QUERY command is sent. These commands were added in the ZBC-2 draft revision 4 (zbc2r04.pdf).</p>
<p>Both of these commands have similar cdb_s and responses hence they are both placed in this utility. The difference is that only the ZONE ACTIVATE command will potentially activate or deactivate zones. Both commands will perform a &quot;Verify activations operation&quot; as defined in ZBC-2 .</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-A</b>, <b>--activate</b></dt> 
<dd>sends a ZONE ACTIVATE command to the <i>DEVICE</i>. The default (i.e. without this option) is to send a ZONE QUERY command.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>sets the ALL field in the cdb.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>when decoding the response to this command, certain sanity checks are done and if they fail a message is sent to stderr and a non-zero exit status is set. If this option is given those sanity checks are bypassed.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response in hexadecimal to stdout. When used once the whole response is output in ASCII hexadecimal with a leading address (starting at 0) on each line. When used twice each zone activation descriptor in the response is output separately in hexadecimal. When used thrice the whole response is output in hexadecimal with no leading address (on each line). <br/> The output format when this option is given thrice is suitable for a later invocation with the <i>--inhex=FN</i> option.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>where <i>FN</i> is a file name whose contents are assumed to be ASCII hexadecimal. If <i>DEVICE</i> is also given then <i>DEVICE</i> is ignored, a warning is issued and the utility continues, decoding the file named <i>FN</i>. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If the <i>--raw</i> option is also given then the contents of <i>FN</i> are treated as binary. <br/> By default it is assumed the response is from a ZONE QUERY command but that shouldn't matter because the response of the ZONE ACTIVATE and ZONE QUERY commands is of the same form.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given (or <i>LEN</i> is zero) then 8192 is used. The maximum allowed value of <i>LEN</i> is 1048576. <br/> The draft standard disallows allocation lengths less than 64.</dd> 
<dt><b>-n</b>, <b>--num</b>=<i>ZS</i></dt> 
<dd>where <i>ZS</i> is placed in the &quot;Number of zones&quot; field in the cdb. This option is usually ignored if the <i>--all</i> option is given. If the <i>--all</i> option is not given, the default value of this field is 1 .</dd> 
<dt><b>-o</b>, <b>--other</b>=<i>ZDID</i></dt> 
<dd>where the <i>ZDID</i> value will be placed in the &quot;Other zone domain ID&quot; field of the cdb to be sent to the <i>DEVICE</i>.</dd> 
<dt><b>-q</b>, <b>--query</b></dt> 
<dd>causes the ZONE QUERY command to be sent to the <i>DEVICE</i>. Since this is the default action, this option is typically not needed. If both this option and the <i>--activate</i> option are given, an error will be reported (and no command will be sent).</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary (to stdout) unless the <i>--inhex=FN</i> option is also given. In that case the input file name (<i>FN</i>) is decoded as binary (and the output is _not_ in binary (but may be hex)).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-z</b>, <b>--zone</b>=<i>ID</i></dt> 
<dd>where <i>ID</i> is placed in the cdb's ZONE ID field. A zone id is a zone start logical block address (LBA). The default value is 0. <i>ID</i> is assumed to be in decimal unless prefixed with '0x' or has a trailing 'h' which indicate hexadecimal. The maximum value that can be given is 2^64 - 2. In the unlikely event of wanting to give 2^64 - 1, enter &quot;-1&quot;.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of sg_z_act_query is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2021-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_zone,sg_rep_zones,sg_reset_wp(sg3_utils)</b></p>
