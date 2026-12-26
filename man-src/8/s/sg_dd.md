---
title: "sg_dd(8)"
name: "sg_dd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_dd/"
description: "sg_dd – copy data to and from files and devices, especially SCSI devices"
---

<p>sg_dd – copy data to and from files and devices, especially SCSI devices</p> <h2>SYNOPSIS</h2>
<p>sg_dd [bs=BS] [conv=CONV] [count=COUNT] [ibs=BS] [if=IFILE] [iflag=FLAGS] [obs=BS] [of=OFILE] [oflag=FLAGS] [seek=SEEK] [skip=SKIP] [--help] [--verbose] [--version]</p><p>[blk_sgio={0|1}] [bpt=BPT] [cdbsz={6|10|12|16}] [cdl=CDL] [coe={0|1|2|3}] [coe_limit=CL] [dio={0|1}] [odir={0|1}] [of2=OFILE2] [retries=RETR] [sync={0|1}] [time={0|1}[,TO]] [verbose=VERB] [--dry-run] [--progress] [--verify]</p><h2>DESCRIPTION</h2>
<p>Copy data to and from any files. Specialized for &quot;files&quot; that are Linux SCSI generic (sg) devices, raw devices or other devices that support the SG_IO ioctl (which are only found in the lk 2.6 series). Similar syntax and semantics to <b><a href="/docs/linux/man/1-dd/">dd</a>(1)</b> command.</p>
<p>The first group in the synopsis above are &quot;standard&quot; Unix <b><a href="/docs/linux/man/1-dd/">dd</a>(1)</b> operands. The second group are extra options added by this utility. Both groups are defined below.</p>
<p>When the <i>--verify</i> option is given, then the read side is the same but the on the write side, the WRITE SCSI command is replaced by the VERIFY SCSI command. If any VERIFY commands yields a sense key of MISCOMPARE then the verify operation will stop. The <i>--verify</i> option can only be used when <i>OFILE</i> is either a sg device or a block device with oflag=sgio also given. When the <i>--verify</i> option is used, this utility works in a similar fashion to the Unix <a href="/docs/linux/man/1-cmp/">cmp</a>(1) command.</p>
<p>This utility is only supported on Linux whereas most other utilities in the sg3_utils package have been ported to other operating systems. A utility called &quot;ddpt&quot; has similar syntax and functionality to sg_dd. ddpt drops some Linux specific features while adding some other generic features. This allows ddpt to be ported to other operating systems.</p>
<p>For support of NVMe storage devices see the section below titled: NVME SUPPORT .</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>blk_sgio</b>={0|1}</dt> 
<dd>when set to 0, block devices (e.g. /dev/sda) are treated like normal files (i.e. <b><a href="/docs/linux/man/2-read/">read</a>(2)</b> and <b><a href="/docs/linux/man/2-write/">write</a>(2)</b> are used for IO). When set to 1, block devices are assumed to accept the SG_IO ioctl and SCSI commands are issued for IO. This is only supported for 2.6 series kernels. Note that ATAPI devices (e.g. cd/dvd players) use the SCSI command set but ATA disks do not (unless there is a protocol conversion as often occurs in the USB mass storage class). If the input or output device is a block device partition (e.g. /dev/sda3) then setting this option causes the partition information to be ignored (since access is directly to the underlying device). Default is 0. See the 'sgio' flag.</dd> 
<dt><b>bpt</b>=<i>BPT</i></dt> 
<dd>each IO transaction will be made using <i>BPT</i> blocks (or less if near the end of the copy). Default is 128 for logical block sizes less that 2048 bytes, otherwise the default is 32. So for bs=512 the reads and writes will each convey 64 KiB of data by default (less if near the end of the transfer or memory restrictions). When cd/dvd drives are accessed, the logical block size is typically 2048 bytes and bpt defaults to 32 which again implies 64 KiB transfers. The block layer when the blk_sgio=1 option is used has relatively low upper limits for transfer sizes (compared to sg device nodes, see /sys/block/&lt;dev_name&gt;/queue/max_sectors_kb ).</dd> 
<dt><b>bs</b>=<i>BS</i></dt> 
<dd>where <i>BS</i> <b>must</b> be the logical block size of the physical device (if either the input or output files are accessed via SCSI commands). Note that this differs from <b><a href="/docs/linux/man/1-dd/">dd</a>(1)</b> which permits <i>BS</i> to be an integral multiple. Default is 512 which is usually correct for disks but incorrect for cdroms (which normally have 2048 byte blocks). For this utility the maximum size of each individual IO operation is <i>BS</i> * <i>BPT</i> bytes.</dd> 
<dt><b>cdbsz</b>={6|10|12|16}</dt> 
<dd>size of SCSI READ and/or WRITE commands issued on sg device names (or block devices when 'iflag=sgio' and/or 'oflag=sgio' is given). Default is 10 byte SCSI command blocks (unless calculations indicate that a 4 byte block number may be exceeded or <i>BPT</i> is greater than 16 bits (65535), in which case it defaults to 16 byte SCSI commands).</dd> 
<dt><b>cdl</b>=<i>CDL</i></dt> 
<dd>allows setting of command duration limits. <i>CDL</i> is either a single value or two values separated by a comma. If one value is given, it applies to both <i>IFILE</i> and <i>OFILE</i> (if they are pass-through devices). If two values are given, the first applies to <i>IFILE</i> while the second applies to <i>OFILE</i>. The value may be from 0 to 7 where 0 is the default and means there are no command duration limits. Command duration limits are only supported by 16 byte READ and WRITE commands (plus READ(32), WRITE(32) and the WRITE SCATTERED command, bit they are used by this utility). If the cdbsz operand is not given and would have a value less than 16, then if <i>CDL</i> is greater than 0, the cdbsz is increased to 16. <br/> Command duration limits can be accesses and changed in the Command duration limit A and B mode pages, plus the Command duration limit T2A and T2B mode pages. The sdparm utility may be used to access and change these mode pages.</dd> 
<dt><b>coe</b>={0|1|2|3}</dt> 
<dd>set to 1 or more for continue on error ('coe'). Only applies to errors on sg devices or block devices with the 'sgio' flag set. Thus errors on other files will stop sg_dd. Default is 0 which implies stop on any error. See the 'coe' flag for more information.</dd> 
<dt><b>coe_limit</b>=<i>CL</i></dt> 
<dd>where <i>CL</i> is the maximum number of consecutive bad blocks stepped over (due to &quot;coe&gt;0&quot;) on reads before the copy terminates. This only applies when <i>IFILE</i> is accessed via the SG_IO ioctl. The default is 0 which is interpreted as no limit. This option is meant to stop the copy soon after unrecorded media is detected while still offering &quot;continue on error&quot; capability.</dd> 
<dt><b>conv</b>=<b>sparse</b></dt> 
<dd>see the CONVERSIONS section below.</dd> 
<dt><b>count</b>=<i>COUNT</i></dt> 
<dd>copy <i>COUNT</i> blocks from <i>IFILE</i> to <i>OFILE</i>. Default is the minimum (of <i>IFILE</i> and <i>OFILE</i>) number of blocks that sg devices report from SCSI READ CAPACITY commands or that block devices (or their partitions) report. Normal files are not probed for their size. If <i>skip=SKIP</i> or <i>seek=SEEK</i> are given and the count is derived (i.e. not explicitly given) then the derived count is scaled back so that the copy will not overrun the device. If the file name is a block device partition and <i>COUNT</i> is not given then the size of the partition rather than the size of the whole device is used. If <i>COUNT</i> is not given (or <i>count=-1</i>) and cannot be derived then an error message is issued and no copy takes place.</dd> 
<dt><b>dio</b>={0|1}</dt> 
<dd>default is 0 which selects indirect (buffered) IO on sg devices. Value of 1 attempts direct IO which, if not available, falls back to indirect IO and notes this at completion. If direct IO is selected and /sys/module/sg/parameters/allow_dio has the value of 0 then a warning is issued (and indirect IO is performed). For finer grain control use 'iflag=dio' or 'oflag=dio'.</dd> 
<dt><b>ibs</b>=<i>BS</i></dt> 
<dd>if given must be the same as <i>BS</i> given to 'bs=' option.</dd> 
<dt><b>if</b>=<i>IFILE</i></dt> 
<dd>read from <i>IFILE</i> instead of stdin. If <i>IFILE</i> is '-' then stdin is read. Starts reading at the beginning of <i>IFILE</i> unless <i>SKIP</i> is given.</dd> 
<dt><b>iflag</b>=<i>FLAGS</i></dt> 
<dd>where <i>FLAGS</i> is a comma separated list of one or more flags outlined below. These flags are associated with <i>IFILE</i> and are ignored when <i>IFILE</i> is stdin.</dd> 
<dt><b>obs</b>=<i>BS</i></dt> 
<dd>if given must be the same as <i>BS</i> given to 'bs=' option.</dd> 
<dt><b>odir</b>={0|1}</dt> 
<dd>when set to one opens block devices (e.g. /dev/sda) with the O_DIRECT flag. User memory buffers are aligned to the page size when set. The default is 0 (i.e. the O_DIRECT flag is not used). Has no effect on sg, normal or raw files. If blk_sgio is also set then both are honoured: block devices are opened with the O_DIRECT flag and SCSI commands are issued via the SG_IO ioctl.</dd> 
<dt><b>of</b>=<i>OFILE</i></dt> 
<dd>write to <i>OFILE</i> instead of stdout. If <i>OFILE</i> is '-' then writes to stdout. If <i>OFILE</i> is /dev/null then no actual writes are performed. If <i>OFILE</i> is '.' (period) then it is treated the same way as /dev/null (this is a shorthand notation). If <i>OFILE</i> exists then it is _not_ truncated; it is overwritten from the start of <i>OFILE</i> unless 'oflag=append' or <i>SEEK</i> is given.</dd> 
<dt><b>of2</b>=<i>OFILE2</i></dt> 
<dd>write output to <i>OFILE2</i>. The default action is not to do this additional write (i.e. when this option is not given). <i>OFILE2</i> is assumed to be a normal file or a fifo (i.e. a named pipe). <i>OFILE2</i> is opened for writing, created if necessary, and closed at the end of the transfer. If <i>OFILE2</i> is a fifo (named pipe) then some other command should be consuming that data (e.g. 'md5sum OFILE2'), otherwise this utility will block.</dd> 
<dt><b>oflag</b>=<i>FLAGS</i></dt> 
<dd>where <i>FLAGS</i> is a comma separated list of one or more flags outlined below. These flags are associated with <i>OFILE</i> and are ignored when <i>OFILE</i> is /dev/null, '.' (period), or stdout.</dd> 
<dt><b>retries</b>=<i>RETR</i></dt> 
<dd>sometimes retries at the host are useful, for example when there is a transport error. When <i>RETR</i> is greater than zero then SCSI READs and WRITEs are retried on error, <i>RETR</i> times. Default value is zero.</dd> 
<dt><b>seek</b>=<i>SEEK</i></dt> 
<dd>start writing <i>SEEK</i> bs-sized blocks from the start of <i>OFILE</i>. Default is block 0 (i.e. start of file).</dd> 
<dt><b>skip</b>=<i>SKIP</i></dt> 
<dd>start reading <i>SKIP</i> bs-sized blocks from the start of <i>IFILE</i>. Default is block 0 (i.e. start of file).</dd> 
<dt><b>sync</b>={0|1}</dt> 
<dd>when 1, does SYNCHRONIZE CACHE command on <i>OFILE</i> at the end of the transfer. Only active when <i>OFILE</i> is a sg device file name or a block device and 'blk_sgio=1' is given.</dd> 
<dt><b>time</b>={0|1}[,<i>TO</i>]</dt> 
<dd>when 1, times transfer and does throughput calculation, outputting the results (to stderr) at completion. When 0 (default) doesn't perform timing. <br/> If that value is followed by a comma, then <i>TO</i> is the command timeout in seconds for SCSI READ, WRITE or VERIFY commands issued by this utility. The default is 60 seconds.</dd> 
<dt><b>verbose</b>=<i>VERB</i></dt> 
<dd>as <i>VERB</i> increases so does the amount of debug output sent to stderr. Default value is zero which yields the minimum amount of debug output. A value of 1 reports extra information that is not repetitive. A value 2 reports cdbs and responses for SCSI commands that are not repetitive (i.e. other that READ and WRITE). Error processing is not considered repetitive. Values of 3 and 4 yield output for all SCSI commands (and Unix read() and write() calls) so there can be a lot of output. This only occurs for scsi generic (sg) devices and block devices when the 'blk_sgio=1' option is set.</dd> 
<dt><b>-d</b>, <b>--dry-run</b></dt> 
<dd>does all the command line parsing and preparation but bypasses the actual copy or read. That preparation may include opening <i>IFILE</i> or <i>OFILE</i> to determine their lengths. This option may be useful for testing the syntax of complex command line invocations in advance of executing them.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>outputs usage message and exits.</dd> 
<dt><b>-p</b>, <b>--progress</b></dt> 
<dd>this option causes a progress report to be output every two minutes until the copy is complete. After the copy is complete a line with &quot;completed&quot; is printed to distinguish the final report from the prior progress reports. When used twice the progress report is every minute, when used three times the progress report is every 30 seconds. <br/> If this option is given then the 'time=1' option is set implicitly.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>when used once, this is equivalent to <i>verbose=1</i>. When used twice (e.g. &quot;-vv&quot;) this is equivalent to <i>verbose=2</i>, etc.</dd> 
<dt><b>-x</b>, <b>--verify</b></dt> 
<dd>do a verify operation (like Unix command <a href="/docs/linux/man/1-cmp/">cmp</a>(1)) rather than a copy. Cannot be used with &quot;oflag=sparse&quot;. <i>of=OFILE</i> must be given and <i>OFILE</i> must be an sg device or a block device with &quot;oflag=sgio&quot; also given. Uses the SCSI VERIFY command with the BYTCHK field set to 1. The VERIFY command is used instead of WRITE when this option is given. There is no VERIFY(6) command. Stops on the first miscompare unless <i>oflag=coe</i> is given.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>outputs version number information and exits.</dd>
</dl> <h2>CONVERSIONS</h2>
<p>One or more conversions can be given to the &quot;conv=&quot; option. If more than one is given, they should be comma separated. sg_dd does not perform the traditional dd conversions (e.g. ASCII to EBCDIC). Recently added conversions overlap somewhat with the flags so some conversions are now supported by sg_dd.</p>
<dl> 
<dt>nocreat</dt> 
<dd>this conversion has the same effect as &quot;oflag=nocreat&quot;, namely: <i>OFILE</i> must exist, it will not be created.</dd> 
<dt>noerror</dt> 
<dd>this conversion is very close to &quot;iflag=coe&quot; and is treated as such. See the &quot;coe&quot; flag. Note that an error on <i>OFILE</i> will stop the copy.</dd> 
<dt>notrunc</dt> 
<dd>this conversion is accepted for compatibility with dd and ignored since the default action of this utility is not to truncate <i>OFILE</i>.</dd> 
<dt>null</dt> 
<dd>has no affect, just a placeholder.</dd> 
<dt>sparse</dt> 
<dd>FreeBSD supports &quot;conv=sparse&quot; so the same syntax is supported in sg_dd. See &quot;sparse&quot; in the FLAGS sections for more information.</dd> 
<dt>sync</dt> 
<dd>is ignored by sg_dd. With dd it means supply zero fill (rather than skip) and is typically used like this &quot;conv=noerror,sync&quot; to have the same functionality as sg_dd's &quot;iflag=coe&quot;.</dd>
</dl> <h2>FLAGS</h2>
<p>Here is a list of flags and their meanings:</p>
<dl> 
<dt>00</dt> 
<dd>this flag is only active with <i>iflag=</i> and when given replaces <i>if=IFILE</i>. If both are given an error is generated. The input will be a stream of zeros, similar to using &quot;if=/dev/zero&quot; alone (but a little quicker), apart from the following case. <br/> If 'iflag=00,ff' is given then the block address (lower 32 bits, in 4 bytes, big endian) is placed, multiple times, in each block. The block address takes into account the <i>skip=SKIP</i> setting. The <b>sgp_dd</b> utility has a <i>--chkaddr</i> option that complements this option.</dd> 
<dt>append</dt> 
<dd>causes the O_APPEND flag to be added to the open of <i>OFILE</i>. For regular files this will lead to data appended to the end of any existing data. Cannot be used together with the <i>seek=SEEK</i> option as they conflict. The default action of this utility is to overwrite any existing data from the beginning of the file or, if <i>SEEK</i> is given, starting at block <i>SEEK</i>. Note that attempting to 'append' to a device file (e.g. a disk) will usually be ignored or may cause an error to be reported.</dd> 
<dt>coe</dt> 
<dd>continue on error. Only active for sg devices and block devices that have the 'sgio' flag set. 'iflag=coe oflag=coe' and 'coe=1' are equivalent. Use this flag twice (e.g. 'iflag=coe,coe') to have the same action as the 'coe=2'. A medium, hardware or blank check error while reading will re-read blocks prior to the bad block, then try to recover the bad block, supplying zeros if that fails, and finally re-read the blocks after the bad block. A medium, hardware or blank check error while writing is noted and ignored. A miscompare sense key during a VERIFY command (i.e. <i>--verify</i> given) is noted and ignored when 'oflag=coe'. The recovery of the bad block when reading uses the SCSI READ LONG command if 'coe' given twice or more (also with the command line option 'coe=2'). Further, the READ LONG will set its CORRCT bit if 'coe' given thrice. SCSI disks may automatically try and remap faulty sectors (see the AWRE and ARRE in the read write error recovery mode page (the sdparm utility can access and possibly change these attributes)). Errors occurring on other files types will stop sg_dd. Error messages are sent to stderr. This flag is similar to 'conv=noerror,sync' in the <b><a href="/docs/linux/man/1-dd/">dd</a>(1)</b> utility. See note about READ LONG below.</dd> 
<dt>dio</dt> 
<dd>request the sg device node associated with this flag does direct IO. If direct IO is not available, falls back to indirect IO and notes this at completion. If direct IO is selected and /sys/module/sg/parameters/allow_dio has the value of 0 then a warning is issued (and indirect IO is performed).</dd> 
<dt>direct</dt> 
<dd>causes the O_DIRECT flag to be added to the open of <i>IFILE</i> and/or <i>OFILE</i>. This flag requires some memory alignment on IO. Hence user memory buffers are aligned to the page size. Has no effect on sg, normal or raw files. If 'iflag=sgio' and/or 'oflag=sgio' is also set then both are honoured: block devices are opened with the O_DIRECT flag and SCSI commands are issued via the SG_IO ioctl.</dd> 
<dt>dpo</dt> 
<dd>set the DPO bit (disable page out) in SCSI READ and WRITE commands. Not supported for 6 byte cdb variants of READ and WRITE. Indicates that data is unlikely to be required to stay in device (e.g. disk) cache. May speed media copy and/or cause a media copy to have less impact on other device users.</dd> 
<dt>dsync</dt> 
<dd>causes the O_SYNC flag to be added to the open of <i>IFILE</i> and/or <i>OFILE</i>. The 'd' is prepended to lower confusion with the 'sync=0|1' option which has another action (i.e. a synchronisation to media at the end of the transfer).</dd> 
<dt>excl</dt> 
<dd>causes the O_EXCL flag to be added to the open of <i>IFILE</i> and/or <i>OFILE</i>.</dd> 
<dt>ff</dt> 
<dd>this flag is only active with <i>iflag=</i> and when given replaces <i>if=IFILE</i>. If both are given an error is generated. The input will be a stream of 0xff bytes (or all bits set), apart from the following case. <br/> If 'iflag=00,ff' is given then the block address (lower 32 bits, in 4 bytes, big endian) is placed, multiple times, in each block. The block address takes into account the <i>skip=SKIP</i> setting.</dd> 
<dt>flock</dt> 
<dd>after opening the associated file (i.e. <i>IFILE</i> and/or <i>OFILE</i>) an attempt is made to get an advisory exclusive lock with the flock() system call. The flock arguments are &quot;FLOCK_EX | FLOCK_NB&quot; which will cause the lock to be taken if available else a &quot;temporarily unavailable&quot; error is generated. An exit status of 90 is produced in the latter case and no copy is done.</dd> 
<dt>fua</dt> 
<dd>causes the FUA (force unit access) bit to be set in SCSI READ and/or WRITE commands. This only has an effect with sg devices or block devices that have the 'sgio' flag set. The 6 byte variants of the SCSI READ and WRITE commands do not support the FUA bit.</dd> 
<dt>nocache</dt> 
<dd>use posix_fadvise() to advise corresponding file there is no need to fill the file buffer with recently read or written blocks.</dd> 
<dt>nocreat</dt> 
<dd>this flag is only active in <i>oflag=FLAGS</i>. If present then <i>OFILE</i> will be opened if it exists. If <i>OFILE</i> doesn't exist then an error is generated. Without this flag a regular (empty) file named <i>OFILE</i> will be created (and then filled). For production quality scripts where <i>OFILE</i> is a device node (e.g. '/dev/sdc') this flag is recommended. It guards against the remote possibility of 'dev/sdc' disappearing temporarily (e.g. a USB memory key removed) resulting in a large regular file called '/dev/sdc' being created.</dd> 
<dt>null</dt> 
<dd>has no affect, just a placeholder.</dd> 
<dt>pt</dt> 
<dd>has the same meaning as the sgio flag. Added for compatibility with the ddpt utility.</dd> 
<dt>random</dt> 
<dd>this flag is only active with <i>iflag=</i> and when given replaces <i>if=IFILE</i>. If both are given an error is generated. The input will be a stream of pseudo random bytes. The Linux <a href="/docs/linux/man/2-getrandom/">getrandom</a>(2) system call is used to create a seed and there after <a href="/docs/linux/man/3-mrand48/">mrand48</a>(3) is used to generate a pseudo random sequence, 4 bytes at a time. The quality of the randomness can be viewed with the ent(1) utility. This is not a high quality random number generator, it is built for speed, not quality. One application is checking the correctness of the copy and verify operations of this utility.</dd> 
<dt>sgio</dt> 
<dd>causes block devices to be accessed via the SG_IO ioctl rather than standard UNIX read() and write() commands. When the SG_IO ioctl is used the SCSI READ and WRITE commands are used directly to move data. sg devices always use the SG_IO ioctl. This flag offers finer grain control compared to the otherwise identical 'blk_sgio=1' option.</dd> 
<dt>sparse</dt> 
<dd>after each <i>BS</i> * <i>BPT</i> byte segment is read from the input, it is checked for being all zeros. If so, nothing is written to the output file unless this is the last segment of the transfer. This flag is only active with the oflag option. It cannot be used when the output is not seekable (e.g. stdout). It is ignored if the output file is /dev/null . Note that this utility does not remove the <i>OFILE</i> prior to starting to write to it. Hence it may be advantageous to manually remove the <i>OFILE</i> if it is large prior to using oflag=sparse. The last segment is always written so regular files will show the same length and so programs like md5sum and sha1sum will generate the same value regardless of whether oflag=sparse is given or not. This option may be used when the <i>OFILE</i> is a raw device but is probably only useful if the device is known to contain zeros (e.g. a SCSI disk after a FORMAT command).</dd>
</dl> <h2>RETIRED OPTIONS</h2>
<p>Here are some retired options that are still present:</p>
<dl> 
<dt>append=0 | 1</dt> 
<dd>when set, equivalent to 'oflag=append'. When clear the action is to overwrite the existing file (if it exists); this is the default. See the 'append' flag.</dd> 
<dt>fua=0 | 1 | 2 | 3</dt> 
<dd>force unit access bit. When 3, fua is set on both <i>IFILE</i> and <i>OFILE</i>; when 2, fua is set on <i>IFILE</i>;, when 1, fua is set on <i>OFILE</i>; when 0 (default), fua is cleared on both. See the 'fua' flag.</dd>
</dl> <h2>NOTES</h2>
<p>Block devices (e.g. /dev/sda and /dev/hda) can be given for <i>IFILE</i>. If neither '-iflag=direct', 'iflag=sgio' nor 'blk_sgio=1' is given then normal block IO involving buffering and caching is performed. If only '-iflag=direct' is given then the buffering and caching is bypassed (this is applicable to both SCSI devices and ATA disks). If 'iflag=sgio' or 'blk_sgio=1' is given then the SG_IO ioctl is used on the given file causing SCSI commands to be sent to the device and that also bypasses most of the actions performed by the block layer (this is only applicable to SCSI devices, not ATA disks). The same applies for block devices given for <i>OFILE</i>.</p>
<p>Various numeric arguments (e.g. <i>SKIP</i>) may include multiplicative suffixes or be given in hexadecimal. See the &quot;NUMERIC ARGUMENTS&quot; section in the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p>
<p>The <i>COUNT</i>, <i>SKIP</i> and <i>SEEK</i> arguments can take 64 bit values (i.e. very big numbers). Other values are limited to what can fit in a signed 32 bit number.</p>
<p>Data usually gets to the user space in a 2 stage process: first the SCSI adapter DMAs into kernel buffers and then the sg driver copies this data into user memory (write operations reverse this sequence). This is called &quot;indirect IO&quot; and there is a 'dio' option to select &quot;direct IO&quot; which will DMA directly into user memory. Due to some issues &quot;direct IO&quot; is disabled in the sg driver and needs a configuration change to activate it. This is typically done with 'echo 1 &gt; /sys/module/sg/parameters/allow_dio'.</p>
<p>All informative, warning and error output is sent to stderr so that dd's output file can be stdout and remain unpolluted. If no options are given, then the usage message is output and nothing else happens.</p>
<p>Even if READ LONG succeeds on a &quot;bad&quot; block when 'coe=2' (or 'coe=3') is given, the recovered data may not be useful. There are no guarantees that the user data will appear &quot;as is&quot; in the first 512 bytes.</p>
<p>A raw device must be bound to a block device prior to using sg_dd. See <b><a href="/docs/linux/man/8-raw/">raw</a>(8)</b> for more information about binding raw devices. To be safe, the sg device mapping to SCSI block devices should be checked with sg_map before use.</p>
<p>Disk partition information can often be found with <b><a href="/docs/linux/man/8-fdisk/">fdisk</a>(8)</b> [the &quot;-ul&quot; argument is useful in this respect].</p>
<p>For sg devices (and block devices when blk_sgio=1 is given) this utility issues SCSI READ and WRITE (SBC) commands which are appropriate for disks and reading from CD/DVD/HD-DVD/BD drives. Those commands are not formatted correctly for tape devices so sg_dd should not be used on tape devices. If the largest block address of the requested transfer exceeds a 32 bit block number (i.e 0xffff) then a warning is issued and the sg device is accessed via SCSI READ(16) and WRITE(16) commands.</p>
<p>The attributes of a block device (partition) are ignored when 'blk_sgio=1' is used. Hence the whole device is read (rather than just the second partition) by this invocation:</p>
<p> <br/> sg_dd if=/dev/sdb2 blk_sgio=1 of=t bs=512</p> <h2>NVME SUPPORT</h2>
<p>Some support for copying from and to NVMe devices in Linux have been added. There are two varieties of NVME &quot;char&quot; devices, examples: /dev/nvme&lt;cid&gt; and /dev/ng&lt;cid&gt;n&lt;nsid&gt; where &lt;cid&gt; is the controller identifier (starting at 0) and &lt;nsid&gt; is the NVMe namespace identifier (starting at 1). The latter form is called &quot;nvme-generic&quot; in /proc/devices . The NVMe block devices have the form: /dev/nvme&lt;cid&gt;n&lt;nsid&gt;[p&lt;part_id&gt;] where the optional &lt;part_id&gt; is the partition identifier (starting at 1). In the case of NVMe block devices the default action of sg_dd is to access them using standard Unix IO (i.e. <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-write/">write</a>(2)). To access them using SCSI/NVMe commands, the flag &quot;sgio&quot; or &quot;pt&quot; needs to be given (e.g. iflag=pt if=/dev/nvme0n1 ).</p>
<p>Just as with partitions on SCSI disks, it is dangerous to access NVMe partitions (e.g. iflag=pt if=/dev/nvme0n1p2) using a pass-through interface. The reason is that both SCSI and NVMe commands are oblivious to any partitioning arrangement which Linux (or any other OS) has set up on those disks. In other words, in the above example the &quot;p2&quot; at the end of if=/dev/nvme0n1p2 is <b>ignored</b> when a pass-through is being used.</p>
<p>The READ and WRITE commands in NVMe are in the &quot;NVM&quot; command set which requires a NVMe namespace to be specified. This means that the char device /dev/nvme0 is not useful for the utility, only administrative commands can be sent to it. That leaves the /dev/ng&lt;cid&gt;n&lt;nsid&gt; as the only NVMe &quot;char&quot; device that can be used with this utility. Since it is not a block device, the standard Unix <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) will not work with it; so the pass-through interface, issuing SCSI/NVME commands, is assumed by this utility.</p>
<p>The term &quot;SCSI/NVME command&quot; refers to the fact that this utility issues SCSI commands and a lower level, within libsgutils, converts them to the corresponding NVMe commands. This action is known as a SCSI to NVMe Translation Layer (SNTL) and the NVMe consortium wrote a white paper on it early in the development of NVMe.</p> <h2>EXAMPLES</h2>
<p>Looks quite similar in usage to dd:</p>
<p> <br/> sg_dd if=/dev/sg0 of=t bs=512 count=1MB</p>
<p>This will copy 1 million 512 byte blocks from the device associated with /dev/sg0 (which should have 512 byte blocks) to a file called t. Assuming /dev/sda and /dev/sg0 are the same device then the above is equivalent to:</p>
<p> <br/> dd if=/dev/sda iflag=direct of=t bs=512 count=1000000</p>
<p>although dd's speed may improve if bs was larger and count was suitably reduced. The use of the 'iflag=direct' option bypasses the buffering and caching that is usually done on a block device.</p>
<p>Using a raw device to do something similar on a ATA disk:</p>
<p> <br/> raw /dev/raw/raw1 /dev/hda <br/> sg_dd if=/dev/raw/raw1 of=t bs=512 count=1MB</p>
<p>To copy a SCSI disk partition to an ATA disk partition:</p>
<p> <br/> raw /dev/raw/raw2 /dev/hda3 <br/> sg_dd if=/dev/sg0 skip=10123456 of=/dev/raw/raw2 bs=512</p>
<p>This assumes a valid partition is found on the SCSI disk at the given skip block address (past the 5 GB point of that disk) and that the partition goes to the end of the SCSI disk. An explicit count is probably a safer option. The partition is copied to /dev/hda3 which is an offset into the ATA disk /dev/hda . The exact number of blocks read from /dev/sg0 are written to /dev/hda (i.e. no padding).</p>
<p>To time a streaming read of the first 1 GB (2 ** 30 bytes) on a disk this utility could be used:</p>
<p> <br/> sg_dd if=/dev/sg0 of=/dev/null bs=512 count=2m time=1</p>
<p>On completion this will output a line like: &quot;time to transfer data was 18.779506 secs, 57.18 MB/sec&quot;. The &quot;MB/sec&quot; in this case is 1,000,000 bytes per second.</p>
<p>The 'of2=' option can be used to copy data and take a md5sum of it without needing to re-read the data:</p>
<p> <br/> mkfifo fif <br/> md5sum fif &amp; <br/> sg_dd if=/dev/sg3 iflag=coe of=sg3.img oflag=sparse of2=fif bs=512</p>
<p>This will image /dev/sg3 (e.g. an unmounted disk) and place the contents in the (sparse) file sg3.img . Without re-reading the data it will also perform a md5sum calculation on the image.</p> <h2>SIGNALS</h2>
<p>The signal handling has been borrowed from dd: SIGINT, SIGQUIT and SIGPIPE output the number of remaining blocks to be transferred and the records in + out counts; then they have their default action. SIGUSR1 causes the same information to be output yet the copy continues. All output caused by signals is sent to stderr.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_dd is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page. Since this utility works at a higher level than individual commands, and there are 'coe' and 'retries' flags, individual SCSI command failures do not necessary cause the process to exit.</p>
<p>An additional exit status of 90 is generated if the flock flag is given and some other process holds the advisory exclusive lock.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert and Peter Allworth.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2023 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cmp/">cmp</a>(1)</p>
<p>There is a web page discussing sg_dd at https://sg.danny.cz/sg/sg_dd.html</p>
<p>A POSIX threads version of this utility called <b>sgp_dd</b> is in the sg3_utils package. Another version from that package is called <b>sgm_dd</b> and it uses memory mapped IO to speed transfers from sg devices.</p>
<p>The lmbench package contains <b>lmdd</b> which is also interesting. For moving data to and from tapes see <b>dt</b> which is found at https://www.scsifaq.org/RMiller_Tools/index.html</p>
<p>To change mode parameters that effect a SCSI device's caching and error recovery see <b>sdparm(sdparm)</b></p>
<p>To verify the data on the media or to verify it against some other copy of the data see <b>sg_verify(sg3_utils)</b></p>
<p>See also <b><a href="/docs/linux/man/8-raw/">raw</a>(8), <a href="/docs/linux/man/1-dd/">dd</a>(1), ddrescue(GNU), ddpt</b></p>
