---
title: "sg_unmap(8)"
name: "sg_unmap"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_unmap/"
description: "sg_unmap – send SCSI UNMAP command (known as 'trim' in ATA specs)"
---

<p>sg_unmap – send SCSI UNMAP command (known as 'trim' in ATA specs)</p> <h2>SYNOPSIS</h2>
<pre><code>sg_unmap [--all=ST,RN[,LA]] [--anchor]
    [--dry-run] [--force] [--grpnum=GN] [--help]
    [--in=FILE] [--lba=LBA,LBA...] [--num=NUM,NUM...]
    [--timeout=TO] [--verbose] [--version]
  DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send a SCSI UNMAP command to <i>DEVICE</i> to unmap one or more logical blocks. This command was introduced in SBC-3 revision 18 under the broad heading of &quot;logical block provisioning&quot;. Logical blocks may also be unmapped by the SCSI WRITE SAME command; see the sg_write_same utility. The unmap capability is closely related to the ATA DATA SET MANAGEMENT command with the &quot;Trim&quot; bit set.</p>
<p>Logical blocks to be unmapped can be specified in one of three ways to this utility. One way is by supplying the start LBAs to the '--lba=' option and the corresponding number(s) to unmap to the '--num=' option. Another way is by putting start LBA and number to unmap pairs in a file whose name is given to the '--in=' option. Alternatively a large segment or all of a disk (SSD) can be unmapped with the <i>--all=ST_RN[,LA]</i> option. All values are assumed to be decimal unless prefixed by &quot;0x&quot; (or &quot;0X&quot;) or have a trailing &quot;h&quot; (or &quot;H&quot;) in which case they are interpreted as hexadecimal. Suffix multipliers are permitted on decimal values (e.g. '--num=1m').</p>
<p>When the '--lba=' option is given then the '--num=' option must also be given. If one has a comma separated list as its argument then the other must have the same number of elements in its list. The arguments can use a single space as a separator but need to be in quotes or escaped to not be misinterpreted by the shell.</p>
<p>With the '--in=FILE' option an even number of values must be found and are interpreted as pairs: the first value in each pair is a starting LBA and the second value is the number to unmap from that LBA. Everything from and including a &quot;#&quot; on a line is ignored as are blank lines. Values may be comma, space and tab separated or appear on separate lines. Each line should not exceed 1023 bytes in length.</p>
<p>Since a lot of data can be lost with this utility, a 15 second &quot;cooling off&quot; period is given before any UNMAP commands are sent. During this period the user is reminded what will happen, and to which device, so they can use control-C (or some other technique) to terminate this utility before any unmapping takes place. This period can be bypassed with the <i>--force</i> option.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-A</b>, <b>--all</b>=<i>ST,RN[,LA]</i></dt> 
<dd>where <i>ST</i> is the starting LBA, <i>RN</i> is the repeat number which is the maximum number of blocks in each SCSI UNMAP command, and <i>LA</i>, if given, is the last LBA to unmap. If <i>LA</i> is not given, then the last LBA on the <i>DEVICE</i> is used. That is obtained by the SCSI READ CAPACITY command.</dd> 
<dt><b>-a</b>, <b>--anchor</b></dt> 
<dd>sets the 'Anchor' bit in the command (introduced in sbc3r22).</dd> 
<dt><b>-d</b>, <b>--dry-run</b></dt> 
<dd>perform all the preparation, including opening <i>DEVICE</i> plus sending a 'standard' SCSI INQUIRY command (and optionally a READ CAPACITY), but exit before performing any SCSI UNMAP commands.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>bypass the 15 second warning period that occurs before any UNMAP commands are sent.</dd> 
<dt><b>-g</b>, <b>--grpnum</b>=<i>GN</i></dt> 
<dd>sets the 'Group number' field to <i>GN</i>. Defaults to a value of zero. <i>GN</i> should be a value between 0 and 63.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-I</b>, <b>--in</b>=<i>FILE</i></dt> 
<dd>where <i>FILE</i> is a file name containing pairs of values. The first member of each pair is a starting LBA and the second member of the pair is the number of logical blocks to unmap from and including that starting LBA. Values are interpreted as decimal unless indicated otherwise. This option cannot be present with the '--lba=' option.</dd> 
<dt><b>-l</b>, <b>--lba</b>=<i>LBA,LBA...</i></dt> 
<dd>where <i>LBA,LBA...</i> is a string of comma (or space) separated values that are interpreted as starting logical block addresses. Each number is interpreted as decimal unless prefixed by '0x' or '0X' (or it has a trailing 'h' or 'H'). An argument that contains any space separators needs to be quoted (or otherwise escaped). When this option is given then the '--num=' option must also be given and they must contain the same number of elements in their arguments.</dd> 
<dt><b>-n</b>, <b>--num</b>=<i>NUM,NUM...</i></dt> 
<dd>where <i>NUM,NUM...</i> is a string of comma (or space) separated values that are interpreted as a number of logical blocks to unmap. Each number is interpreted as decimal unless prefixed by '0x' or '0X' (or it has a trailing 'h' or 'H'). Note that 0 blocks is acceptable. An argument that contains any space separators needs to be quoted (or otherwise escaped). When this option is given then the '--lba=' option must also be given and they must contain the same number of elements in their arguments.</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>TO</i></dt> 
<dd>where <i>TO</i> is a timeout value (in seconds) for the UNMAP command. The default value is 60 seconds.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>Some limits: an LBA can be up to 64 bits, a NUM up to 32 bits (imposed by structure of UNMAP SCSI command parameter data). The NUM is further constrained by the MAXIMUM UNMAP LBA COUNT field in the BLOCK LIMITS VPD page (0xb0). The maximum number of LBA,NUM pairs is limited to 128 by this utility and may be further constrained by the MAXIMUM UNMAP BLOCK DESCRIPTOR COUNT field in the BLOCK LIMITS VPD page.</p>
<p>Since it is unclear how long the UNMAP command will take to execute a '--timeout=&quot; option has been provided. The default timeout period is 60 seconds. If all the logical blocks on a logical unit (e.g. a disk drive) are to be unmapped then the FORMAT UNIT SCSI command (see the sg_format utility) may be considered as an alternative.</p>
<p>Support for logical block provisioning is indicated by the LBPME bit in the response to the SCSI READ CAPACITY (16) command (see the sg_readcap utility).</p>
<p>In SBC-3 revision 25 the LBPU and ANC_SUP bits where added to the Logical Block Provisioning VPD page. When LBPU is set it indicates that the device supports the UNMAP command. When the ANC_SUP bit is set it indicates the device supports anchored LBAs.</p>
<p>The SCSI UNMAP command does the &quot;right thing&quot; with respect to command queueing. However its ATA counterpart: the DATA SET MANAGEMENT command with the &quot;Trim&quot; bit set does not interact well with SATA queueing known as NCQ. To address this problem T13 have introduced a new command called SFQ DATA SET MANAGEMENT which also has a Trim bit.</p> <h2>EXAMPLES</h2>
<p>In the examples directory of the sg3_utils package there is a sg_unmap_example.txt file that shows the format that the '--in=' option accepts.</p>
<p>To unmap all blocks from and including LBA 0x2000 to the end of the device (e.g. disk or SSD) with each SCSI UNMAP command given 1024 blocks to unmap:</p>
<p> <br/> sg_unmap --all=0x2000,1k /dev/sg2</p>
<p>Add '--force' to bypass the 15 seconds of warnings. So '--force' is appropriate for batch files.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_unmap is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2018 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_format,sg_get_lba_status,sg_readcap,sg_vpd,sg_write_same(sg3_utils)</b></p>
