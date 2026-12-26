---
title: "sg_read_long(8)"
name: "sg_read_long"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_read_long/"
description: "sg_read_long – send a SCSI READ LONG command"
---

<p>sg_read_long – send a SCSI READ LONG command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_read_long [--16] [--correct]
    [--help] [--lba=LBA] [--out=OF] [--pblock]
    [--readonly] [--verbose] [--version]
    [--xfer_len=BTL] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send SCSI READ LONG command to <i>DEVICE</i>. The read buffer is output in hex and ASCII to stdout or placed in a file. Note that the data returned includes the logical block data (typically 512 bytes for a disk) plus ECC information (whose format is proprietary) plus optionally other proprietary data. Note that the logical block data may be encoded or encrypted.</p>
<p>In SBC-4 revision 7 the SCSI READ LONG (10 and 16 byte) commands were made obsolete. In the same revision all uses of SCSI WRITE LONG (10 and 16 byte) commands were made obsolete apart from the case in which the WR_UNCOR bit is set.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-S</b>, <b>--16</b></dt> 
<dd>uses a SCSI READ LONG(16) command. The default action is to use a SCSI READ LONG(10) command. The READ LONG(10) command has a 32 bit field for the lba while READ LONG(16) has a 64 bit field.</dd> 
<dt><b>-c</b>, <b>--correct</b></dt> 
<dd>sets the 'CORRCT' bit in the SCSI READ LONG command. When set the data is corrected by the ECC before being transferred back to this utility. The default is to leave the 'CORRCT' bit clear in which case the data is not corrected.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-l</b>, <b>--lba</b>=<i>LBA</i></dt> 
<dd>where <i>LBA</i> is the logical block address of the sector to read. Assumed to be in decimal unless prefixed with '0x' (or has a trailing 'h'). Defaults to lba 0. If the lba is larger than can fit in 32 bits then the <i>--16</i> option should be used.</dd> 
<dt><b>-o</b>, <b>--out</b>=<i>OF</i></dt> 
<dd>instead of outputting ASCII hex to stdout, send it in binary to the file called <i>OF</i>. If '-' is given for <i>OF</i> then the (binary) output is sent to stdout. Note that all informative and error output is sent to stderr.</dd> 
<dt><b>-p</b>, <b>--pblock</b></dt> 
<dd>sets the 'PBLOCK' bit in the SCSI READ LONG command. When set the physical block (plus ECC data) containing the requested logical block address is read. The default is to leave the 'PBLOCK' bit clear in which case the logical block (plus any ECC data) is read.</dd> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>opens the DEVICE read-only rather than read-write which is the default. The Linux sg driver needs read-write access for the SCSI READ LONG command but other access methods may require read-only access.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-x</b>, <b>--xfer_len</b>=<i>BTL</i></dt> 
<dd>where <i>BTL</i> is the byte transfer length (default to 520). If the given value (or the default) does not match the &quot;long&quot; block size of the device, the appropriate <i>BTL</i> is deduced from the error response and printed (to stderr). The idea is that the user will retry this utility with the correct transfer length.</dd>
</dl> <h2>NOTES</h2>
<p>If a defective block is found and its contents, if any, has been retrieved then &quot;sg_reassign&quot; could be used to map out the defective block. Associated with such an action the number of elements in the &quot;grown&quot; defect list could be monitored (with &quot;sg_reassign --grown&quot;) as the disk could be nearing the end of its useful lifetime.</p>
<p>Various numeric arguments (e.g. <i>LBA</i>) may include multiplicative suffixes or be given in hexadecimal. See the &quot;NUMERIC ARGUMENTS&quot; section in the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p>
<p>As a data point, Fujitsu uses a 54 byte ECC (per block) which is capable of correcting up to a single burst error or 216 bits &quot;on the fly&quot;. [Information obtained from MAV20xxrc product manual.]</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_read_long is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2016 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_reassign, sg_write_long, sg_dd</b></p>
