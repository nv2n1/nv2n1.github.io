---
title: "scsiformat(8)"
name: "scsiformat"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsiformat/"
description: "scsiformat – low level format an scsi disk device"
---

<p>scsiformat – low level format an scsi disk device</p> <h2>SYNOPSIS</h2>
<pre><code>scsiformat [-options...] device</code></pre><h2>DESCRIPTION</h2>
<p>Low level formats the SCSI device identified by the scsi disk or generic scsi device node <i>device</i>. You must be root to perform this operation. <b>scsiformat</b> will ask a simple question to get your confirmation and check if partitions on <i>device</i> are still mounted. Possible swap spaces on <i>device</i> are <b><a href="/docs/linux/man/8-swapoff/">swapoff</a></b>(8)'ed prior to formatting.</p>
<p>During formatting a file like <i>/tmp/scsiformat.xx:xx:xx:xx:xxxxxxxx</i> is used to hold some status information.</p>
 <h2>OPTIONS</h2>
<p><b>scsiformat</b> supports the following option switches:</p>
 <h3>a) Controlling a/synchronous operation</h3>
<dl> 
<dt><b>-b </b><i>n</i></dt> 
<dd>block during the format operation. This makes any display of real progress indicators impossible. However, cheesy SCSI devices	will need it. Scsiformat assumes that the operation will need about <i>n</i> seconds and provides some progress indication according to that. <b>-b0</b> does not print any process indication, just sits and blocks until formatting completes.</dd>
<dd>Read the <b>BUGS</b> section below!  </dd></dl>
<dl> 
<dt><b>-T</b></dt> 
<dd>just check for a running format command and output statistics. A file <i>/tmp/scsiformat.*</i> is used to hold the starting time of the format operation. If formatting completed, this file is removed by the formatting <b>scsiformat</b> call (which forks of a child just for this purpose). The exit state of <b>scsiformat</b> is true as long as the format operation is still in progress. A left over <i>/tmp/scsiformat.*</i> file will make scsiformat think a program still runs. It will not accept and remove files older than 48h nevertheless.  </dd> 
<dt><b>-t </b><i>n</i></dt> 
<dd>check progress every <i>n</i> seconds (default is 5). <b>-t0</b> makes scsiformat return without displaying progress.  </dd>
</dl> <h3>b) Interleave factor</h3>
<dl> 
<dt><b>-i </b><i>n</i></dt> 
<dd>sets the sector interleave factor to be used. Usually you should stick with the default <b>-i0</b> which selects a vendor specific default.  </dd>
</dl> <h3>c) Initialisation pattern</h3>
<p>By default the target will initialise the formatted sectors with a vendor specific test pattern.</p>

<dl> 
<dt><b>-I</b><i> sequence of bytes in hex</i></dt> 
<dd>the bytes given in hex characters are repeated and used to init all blocks on the device.  </dd> 
<dt><b>-L</b></dt> 
<dd>The first four bytes of each logical block are set to the number of the logical block.</dd> 
<dt><b>-P</b></dt> 
<dd>The first four bytes of each physical block are set to the number of logical block, it will occur in.  </dd>
</dl> <h3>c) Defect management</h3>
<dl> 
<dt><b>-e</b></dt> 
<dd>Erase the grown defect list prior to formatting. You can issue new defects for the grown defect list nevertheless and media certification may add defects too.  </dd> 
<dt><b>-p</b></dt> 
<dd>Ignore the vendor's primary defect list. This is not recommended as the vendor probably had a reason to specify these primary defects.  </dd> 
<dt><b>-c</b></dt> 
<dd>Do not perform a media surface certification. This may speed up formatting but is also not recommended.  </dd> 
<dt><b>-s</b></dt> 
<dd>Stop when unable to access primary or grown defects due to some internal error in the target device. When not given, formatting continues but returns a recovered error upon completion. (Which is probably not well supported by <b>scsiformat</b>).  </dd> 
<dt><b>-S</b></dt> 
<dd>Erase MODE SELECT settings stored in NVRAM. These are those you can set with <b>scsiinfo</b>(8) or <b>scsi-config</b>(8).  </dd> 
<dt><b>-d </b><i>int</i><b>, ...</b></dt> 
<dd>A comma separated list of logical blocks to mark as defect. Using this defect format is discouraged as there no clear concept of what a logical block is here because the format command may move around logical blocks and change the number of available blocks. <p>The number can be preceded by <b>0</b> or <b>0x</b> for octal or hexadecimal notation.</p>  </dd> 
<dt><b>-D </b><i>int</i><b>:</b><i>int</i><b>:</b><i>int</i><b>, ...</b></dt> 
<dd>A comma separated list of expressions of the form <b>C:H:S</b> specifying a defect at physical location Cylinder:Head:Sector. A Sector <b>S</b> of <b>-1</b> marks the whole track as bad. <p>The number can be preceded by <b>0</b> or <b>0x</b> for octal or hexadecimal notation.</p>  </dd> 
<dt><b>-B </b><i>int</i><b>:</b><i>int</i><b>:</b><i>int</i><b>, ...</b></dt> 
<dd>A comma separated list of expressions of the from <b>C:H:B</b> specifying defects at Cylinder:Head:Bytes from Index. Again, a Bytes from Index value <b>B</b> of <b>-1</b> marks the whole track as bad. <p>The number can be preceded by <b>0</b> or <b>0x</b> for octal or hexadecimal notation.</p> </dd>
</dl>
<p>You can specify more than one of the <b>-d</b>, <b>-D</b>, <b>-B</b> options but you must stick to one defect format!</p>
 <h3>d) Simple partitioning</h3>
<p>For your convenience, <b>scsiformat</b> allow to preset the partition table in a simple way which often suffices for removable medias. This is not intended as a replacement for <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) though.</p>

<dl> 
<dt><b>-f </b><i>arg</i></dt> 
<dd>perform simple partitioning. <b>-fdos</b> sets up begin and start of the partition on cylinder boundaries. <b>-ftight</b> does use as much of the disk as possible (but may confuse OS's other than Linux). <p>If you do not specify <b>-f</b> at all, <b>scsiformat</b> will not initialise the partition table. As it has to tell the kernel that the disk was reformatted and the kernel will try to to read the partition table, you are like to get some kernel warnings then.</p>  </dd> 
<dt><b>-G </b><i>heads</i><b>x</b><i>sectors</i></dt> 
<dd>set the disk geometry (Heads x Sectors) as DOS will see it for use in the partition table. If you don't specify it, scsiformat will ask the kernel what it thinks DOS will get from the adapters BIOS. This call might fail or return bogus data though. A wrong setting will not affect linux, but other OS's and esp. DOS and the BIOS (for booting).  </dd> 
<dt><b>-y </b><i>type</i></dt> 
<dd>set the type for the partition to set. <i>type</i> is a two digit hex number. See <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8),<b>command</b> <b>t for a list. Defaults to</b> <b>83</b> (Linux native).  </dd> 
<dt><b>-M </b><i>size</i></dt> 
<dd>Create a primary partition number 1 of maximal size <i>size</i>MB. When <i>size</i> is <b>0</b>, no partition is created, and thus the partition table is simply initialised to be valid (but empty). If the size exceeds the disk capacity, a partition as large as possible is made. Defaults to <b>99999</b>.  </dd>
</dl> <h3>e) Miscellaneous</h3>
<dl> 
<dt><b>-H</b></dt> 
<dd>print some command line help to stdout.</dd> 
<dt><b>-v</b></dt> 
<dd>print version information.  </dd> 
<dt><b>-F </b><i>arg</i></dt> 
<dd>forced operation, do not ask prior to format. <i>arg</i> must be <b>'Ene Mene Meck, und Du bist weg!'</b> with proper spaces and capitalisation. (this is a German child rhyme kissing someone goodbye...)  </dd> 
<dt><b>-V</b></dt> 
<dd>print some debugging information.  </dd> 
<dt><b>-X</b></dt> 
<dd>all output is printed in numerics, useful for GUI interfaces like <b>tk_scsiformat</b>(8). Also makes all operations non blocking. (By forking of a child process for those scsi operations which would block).  </dd> 
<dt><b>-o</b></dt> 
<dd>The settings of the flags <b>-c</b>, <b>-p</b>, <b>-s</b>, <b>-S</b>, <b>-I</b>, <b>-L</b>, <b>-P</b> are obeyed. If you specify one of these, <b>-o</b> is silently added. Without <b>-o</b> or one of these flags some factory default is used. Specifying <b>-o</b> explicitly will allow you to not use any of these options which might not be the default chosen by the target device otherwise.  </dd>
</dl> <h2>RETURN CODES</h2>
<p>Apart from the codes returned by the <b>-T</b> flag, <b>scsiformat</b> will generally return 1 for system errors, 2 for user errors, and 0 for successful operation.</p>
 <h2>BUGS</h2>
<p>Old status files in <i>/tmp</i> will confuse the <b>-T</b> option. However, they are removed after 48 hours.</p>
<p>I was unable to get hold of a disk supporting querying the progress status (and which I could stand to lose all data on). Therefore I commented out the support for this from the source code using a <b>BLOCKING_ONLY</b>#define. You are welcome to try and make this work.</p>
<p>Restrictions of the <b>SCSI_IOCTL_SEND_COMMAND</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call for the <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4) device make it impossible to issue a <b>FORMAT_UNIT</b> command with more than 4096 bytes of arguments. This could be avoided by using the proper generic scsi device <i>/dev/sg*</i> instead, at least where the kernel is compiled to support it. Most of the time this is not needed though and thus I'm myself to lazy to do it.</p> <h2>FILES</h2>
<p><i>/tmp/scsiformat.xx:xx:xx:xx:xxxxxxxx</i> <br/> <i>/dev/sd*</i> <br/> <i>/dev/sg*</i></p>
 <h2>SEE ALSO</h2>
<p><b>tk_scsiformat</b>(8), <b>scsiinfo</b>(8), <b>scsi-config</b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4).</p>
 <h2>AUTHOR</h2>
<p>Michael Weller &lt;eowmob@exp-math.uni-essen.de&gt;</p>
