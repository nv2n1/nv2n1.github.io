---
title: "sg_rep_density(8)"
name: "sg_rep_density"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_rep_density/"
description: "sg_rep_density – send SCSI REPORT DENSITY SUPPORT command"
---

<p>sg_rep_density – send SCSI REPORT DENSITY SUPPORT command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_rep_density [--help] [--hex] [--inhex=FN] [--maxlen=LEN] [--media] [--raw] [--readonly] [--typem] [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI REPORT DENSITY command to <i>DEVICE</i> and outputs the data returned. This command is tape drive specific. This command is found in the SSC-5 draft standard, revision 6 (ssc5r06.pdf). This command was present in the SSC-2 standard (ANSI INCITS 380-2003).</p>
<p>By default this utility requests the density code descriptors supported by the <i>DEVICE</i> (e.g. a tape drive) and decodes the response. If the <i>--typem</i> option is given it fetches the medium type descriptors supported by the <i>DEVICE</i> and decodes the response. When the <i>--media</i> option is given the density code or medium type descriptors supported by the media inside the <i>DEVICE</i> (e.g. a tape cartridge) are fetched.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response in hexadecimal to stdout. When used once the whole response is output in ASCII hexadecimal, prefixed by an address (starting at 0) on each line. When used twice the whole response is output in hexadecimal with no leading address (on each line). <br/> Using this option three times will produce output that can be redirected to a file and later given to another invocation using the <i>--inhex=FN</i> option.</dd> 
<dt><b>-i</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd>where <i>FN</i> is a file name whose contents are assumed to be ASCII hexadecimal. If <i>DEVICE</i> is also given then <i>DEVICE</i> is ignored, a warning is issued and the utility continues, decoding the file named <i>FN</i>. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If the <i>--raw</i> option is also given then the contents of <i>FN</i> are treated as binary.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given (or <i>LEN</i> is zero) then 8192 is used. The maximum allowed value of <i>LEN</i> is 65535.</dd> 
<dt><b>-M</b>, <b>--media</b></dt> 
<dd>sets the MEDIA bit in the cdb which causes the density codes (or medium types) supported by the tape cartridge in the drive to be placed in the response. The default is to request the density codes (or medium types) supported by the tape drive itself. <br/> If there is no &quot;medium&quot; (e.g. tape cartridge) present in the drive the SCSI command will fail with a &quot;not ready&quot; sense key.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output the SCSI response (i.e. the data-out buffer) in binary (to stdout) unless the <i>--inhex=FN</i> option is given. <br/> When used together with the <i>--inhex=FN</i> option then the contents of <i>FN</i> are treated as binary (rather than hexadecimal).</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-t</b>, <b>--typem</b></dt> 
<dd>sets the MEDIUM TYPE bit in the cdb which causes the medium types supported by the tape drive (or tape cartridge) to be placed in the response. The default is to request the density codes.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of sg_rep_density is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg3_utils(sg3_utils)</b></p>
