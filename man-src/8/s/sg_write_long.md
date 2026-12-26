---
title: "sg_write_long(8)"
name: "sg_write_long"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_write_long/"
description: "sg_write_long – send SCSI WRITE LONG command"
---

<p>sg_write_long – send SCSI WRITE LONG command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_write_long [--16] [--cor_dis]
    [--help] [--in=IF] [--lba=LBA] [--pblock]
    [--verbose] [--version] [--wr_uncor]
    [--xfer_len=BTL] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send the SCSI WRITE LONG (10 or 16 byte) command to <i>DEVICE</i>. The buffer to be written to the <i>DEVICE</i> is filled with <b>0xff</b> bytes or read from the <i>IF</i> file. This buffer includes the logical data (e.g. 512 bytes) and the ECC bytes.</p>
<p>This utility can be used to generate a MEDIUM ERROR at a specific logical block address. This can be useful for testing error handling. Prior to such a test, the <b>sg_dd</b> utility could be used to copy the original contents of the logical block address to some safe location. After the test the <b>sg_dd</b> utility could be used to write back the original contents of the logical block address. An alternate strategy would be to read the &quot;long&quot; contents of the logical block address with <b>sg_read_long</b> utility prior to testing and restore it with this utility after testing.</p>
<p><b>Take care:</b> If recoverable errors are being injected (e.g. only one or a few bits changed so that the ECC is able to correct the data) then care should be taken with the settings in the &quot;read write error recovery&quot; mode page. Specifically if the ARRE (for reads) and/or AWRE (for writes) are set then recovered errors will cause the lba to be reassigned (and the old location to be added to the grown defect list (PLIST)). This is not easily reversed and uses (one of the finite number of) the spare sectors set aside for this purpose. If in doubt it is probably safest to clear the ARRE and AWRE bits. These bits can be checked and modified with the sdparm utility. For example: &quot;sdparm -c AWRE,ARRE /dev/sda&quot; will clear the bits until the disk is power cycled.</p>
<p>In SBC-4 revision 7 all uses of SCSI WRITE LONG (10 and 16 byte) commands were made obsolete apart from the case in which the WR_UNCOR bit is set. The SCSI READ LONG (10 and 16 byte) commands were made obsolete in the same revision.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-S</b>, <b>--16</b></dt> 
<dd>send a SCSI WRITE LONG (16) command to <i>DEVICE</i>. The default action (in the absence of this option) is to send a SCSI WRITE LONG (10) command.</dd> 
<dt><b>-c</b>, <b>--cor_dis</b></dt> 
<dd>sets the correction disabled (i.e 'COR_DIS') bit. This inhibits various other mechanisms such as automatic block reallocation, error recovery and various informational exception conditions being triggered. This bit is relatively new in SBC-3 .</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-i</b>, <b>--in</b>=<i>IF</i></dt> 
<dd>read data (binary) from file named <i>IF</i> and use it for the SCSI WRITE LONG command. If <i>IF</i> is &quot;-&quot; then stdin is read. If this option is not given then 0xff bytes are used as fill.</dd> 
<dt><b>-l</b>, <b>--lba</b>=<i>LBA</i></dt> 
<dd>where <i>LBA</i> is the logical block address of the sector to overwrite. Defaults to lba 0 which is a dangerous block to overwrite on a disk that is in use. Assumed to be in decimal unless prefixed with '0x' or has a trailing 'h'. If <i>LBA</i> is larger than can fit in 32 bits then the <i>--16</i> option should be used.</dd> 
<dt><b>-p</b>, <b>--pblock</b></dt> 
<dd>sets the physical block (i.e 'PBLOCK') bit. This instructs <i>DEVICE</i> to use the given data (unless <i>--wr_uncor</i> is also given) to write to the physical block specified by <i>LBA</i>. The default action is to write to the logical block corresponding to the given lba. This bit is relatively new in SBC-3 .</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the degree of verbosity (debug messages).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version string then exit.</dd> 
<dt><b>-w</b>, <b>--wr_uncor</b></dt> 
<dd>sets the &quot;write uncorrected&quot; (i.e 'WR_UNCOR') bit. This instructs the <i>DEVICE</i> to flag the given lba (or the physical block that contains it if <i>--pblock</i> is also given) as having an unrecoverable error associated with it. Note: no data is transferred to <i>DEVICE</i>, other than the command (i.e. the cdb). In the absence of this option, the default action is to use the provided data or 0xff bytes (<i>--xfer_len=BTL</i> in length) and write it to <i>DEVICE</i>. This bit is relatively new in SBC-3 .</dd> 
<dt><b>-x</b>, <b>--xfer_len</b>=<i>BTL</i></dt> 
<dd>where <i>BTL</i> is the byte transfer length (default to 520). If the given value (or the default) does not match the &quot;long&quot; block size of the device, nothing is written to <i>DEVICE</i> and the appropriate xfer_len value may be deduced from the error response which is printed (to stderr).</dd>
</dl> <h2>NOTES</h2>
<p>Various numeric arguments (e.g. <i>LBA</i>) may include multiplicative suffixes or be given in hexadecimal. See the &quot;NUMERIC ARGUMENTS&quot; section in the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p>
<p>The 10 byte SCSI WRITE LONG command limits the logical block address to a 32 bit quantity. For larger LBAs use the <i>--16</i> option for the SCSI WRITE LONG (16) command.</p> <h2>EXAMPLES</h2>
<p>This section outlines setting up a block with corrupted data, checking the error condition, then restoring useful contents to that sector.</p>
<p>First, if the data in a sector is important, save it with the sg_read_long utility:</p>
<p> <br/> sg_read_long --lba=0x1234 --out=0x1234_1.img -x <i>BTL</i> /dev/sda</p>
<p>This utility may need to be executed several time in order to determine what the correct value for <i>BTL</i> is. Next use this utility to &quot;corrupt&quot; that sector. That might be done with:</p>
<p> <br/> sg_write_long --lba=0x1234 -x <i>BTL</i> /dev/sda</p>
<p>This will write a sector (and ECC data) of 0xff bytes. Some disks may reject this (at least one of the author's does). Another approach is to copy the 0x1234_1.img file (to 0x1234_2.img in this example) and change some values with a hex editor. Then write the changed image with:</p>
<p> <br/> sg_write_long --lba=0x1234 --in=0x1234_2.img -x <i>BTL</i> /dev/sda</p>
<p>Yet another approach is to use the <i>--wr_uncor</i> option, if supported:</p>
<p> <br/> sg_write_long --lba=0x1234 --wr_uncor /dev/sda</p>
<p>Next we use the sg_dd utility to check that the sector is corrupted. Here is an example:</p>
<p> <br/> sg_dd if=/dev/sda blk_sgio=1 skip=0x1234 of=. bs=512 count=1 verbose=4</p>
<p>Notice that the &quot;blk_sgio=1&quot; option is given. This is to make sure that the sector is read (and no others) and the error is fully reported. The &quot;blk_sgio=1&quot; option causes the SG_IO ioctl to be used by sg_dd rather than the block subsystem.</p>
<p>Finally we should restore sector 0x1234 to a non-corrupted state. A sector full of zeros could be written with:</p>
<p> <br/> sg_dd if=/dev/zero of=/dev/sda blk_sgio=1 seek=0x1234 bs=512 count=1</p>
<p>This will result in a sector (block) with 512 bytes of 0x0 without a MEDIUM ERROR since the ECC and associated data will be regenerated and thus well formed. The 'blk_sgio=1' option is even more important in this case as it may stop the block subsystem doing a read before write (since the read will most likely fail). Another approach is to write back the original contents:</p>
<p> <br/> sg_write_long --lba=0x1234 --in=0x1234_1.img -x <i>BTL</i> /dev/sda</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_write_long is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Saeed Bishara. Further work by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2016 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_read_long, sg_dd (both in sg3_utils), sdparm(sdparm)</b></p>
