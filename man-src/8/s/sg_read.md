---
title: "sg_read(8)"
name: "sg_read"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_read/"
description: "sg_read – read multiple blocks of data, optionally with SCSI READ commands"
---

<p>sg_read – read multiple blocks of data, optionally with SCSI READ commands</p> <h2>SYNOPSIS</h2>
<pre><code>sg_read [blk_sgio=0|1] [bpt=BPT]
    [bs=BS] [cdbsz=6|10|12|16] count=COUNT [dio=0|1]
    [dpo=0|1] [fua=0|1] if=IFILE [mmap=0|1]
    [no_dxfer=0|1] [odir=0|1] [skip=SKIP] [time=TI]
    [verbose=VERB] [--help] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>Read data from a Linux SCSI generic (sg) device, a block device or a normal file with each read command issued to the same offset or logical block address (lba). This can be used to test (or time) disk caching, SCSI (or some other) transport throughput, and/or SCSI command overhead.</p>
<p>When the <i>COUNT</i> value is positive, then up to <i>BPT</i> blocks are read at a time, until the <i>COUNT</i> is exhausted. Each read operation starts at the same lba which, if <i>SKIP</i> is not given, is the beginning of the file or device.</p>
<p>The <i>COUNT</i> value may be negative when <i>IFILE</i> is a sg device or is a block device with 'blk_sgio=1' set. Alternatively 'bpt=0' may be given. In these cases |<i>COUNT</i>| &quot;zero block&quot; SCSI READ commands are issued. &quot;Zero block&quot; means &quot;do nothing&quot; for SCSI READ 10, 12 and 16 byte commands (but not for the 6 byte variant). In practice &quot;zero block&quot; SCSI READ commands have low latency and so are one way to measure SCSI command overhead.</p>
<p>Please note: this is a very old utility that uses 32 bit integers for disk LBAs and the count. Hence it will not be able to address beyond 2 Terabytes on a disk with logical blocks that are 512 bytes long. Alternatives are the sg_dd and ddpt utilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>blk_sgio</b>=0 | 1</dt> 
<dd>The default action of this utility is to use the Unix read() command when the <i>IFILE</i> is a block device. In lk 2.6 many block devices can handle SCSI commands issued via the SG_IO ioctl. So when this option is set the SG_IO ioctl sends SCSI READ commands to <i>IFILE</i> if it is a block device.</dd> 
<dt><b>bpt</b>=<i>BPT</i></dt> 
<dd>where <i>BPT</i> is the maximum number of blocks each read operation fetches. Fewer blocks will be fetched when the remaining <i>COUNT</i> is less than <i>BPT</i>. The default value for <i>BPT</i> is 128. Note that each read operation starts at the same lba (as given by <i>skip=SKIP</i> or 0). If 'bpt=0' then the <i>COUNT</i> is interpreted as the number of zero block SCSI READ commands to issue.</dd> 
<dt><b>bs</b>=<i>BS</i></dt> 
<dd>where <i>BS</i> is the size (in bytes) of each block read. This <b>must</b> be the block size of the physical device (defaults to 512) if SCSI commands are being issued to <i>IFILE</i>.</dd> 
<dt><b>cdbsz</b>=6 | 10 | 12 | 16</dt> 
<dd>size of SCSI READ commands issued on sg device names, or block devices if 'blk_sgio=1' is given. Default is 10 byte SCSI READ cdbs.</dd> 
<dt><b>count</b>=<i>COUNT</i></dt> 
<dd>when <i>COUNT</i> is a positive number, read that number of blocks, typically with multiple read operations. When <i>COUNT</i> is negative then |<i>COUNT</i>| SCSI READ commands are performed requesting zero blocks to be transferred. This option is mandatory.</dd> 
<dt><b>dio</b>=0 | 1</dt> 
<dd>default is 0 which selects indirect IO. Value of 1 attempts direct IO which, if not available, falls back to indirect IO and notes this at completion. This option is only active if <i>IFILE</i> is an sg device. If direct IO is selected and /sys/module/sg/parameters/allow_dio has the value of 0 then a warning is issued (and indirect IO is performed)</dd> 
<dt><b>dpo</b>=0 | 1</dt> 
<dd>when set the disable page out (DPO) bit in SCSI READ commands is set. Otherwise the DPO bit is cleared (default).</dd> 
<dt><b>fua</b>=0 | 1</dt> 
<dd>when set the force unit access (FUA) bit in SCSI READ commands is set. Otherwise the FUA bit is cleared (default).</dd> 
<dt><b>if</b>=<i>IFILE</i></dt> 
<dd>read from this <i>IFILE</i>. This argument must be given. If the <i>IFILE</i> is a normal file then it must be seekable (if (<i>COUNT</i> &gt; <i>BPT</i>) or <i>skip=SKIP</i> is given). Hence stdin is not acceptable (and giving &quot;-&quot; as the <i>IFILE</i> argument is reported as an error).</dd> 
<dt><b>mmap</b>=0 | 1</dt> 
<dd>default is 0 which selects indirect IO. Value of 1 causes memory mapped IO to be performed. Selecting both dio and mmap is an error. This option is only active if <i>IFILE</i> is an sg device.</dd> 
<dt><b>no_dxfer</b>=0 | 1</dt> 
<dd>when set then DMA transfers from the device are made into kernel buffers but no further (i.e. there is no second copy into the user space). The default value is 0 in which case transfers are made into the user space. When neither mmap nor dio is set then data transfer are copied via kernel buffers (i.e. a double copy). Mainly for testing.</dd> 
<dt><b>odir</b>=0 | 1</dt> 
<dd>when set opens an <i>IFILE</i> which is a block device with an additional O_DIRECT flag. The default value is 0 (i.e. don't open block devices O_DIRECT).</dd> 
<dt><b>skip</b>=<i>SKIP</i></dt> 
<dd>all read operations will start offset by <i>SKIP</i> bs-sized blocks from the start of the input file (or device).</dd> 
<dt><b>time</b>=<i>TI</i></dt> 
<dd>When <i>TI</i> is 0 (default) doesn't perform timing. When 1, times transfer and does throughput calculation, starting at the first issued command until completion. When 2, times transfer and does throughput calculation, starting at the second issued command until completion. When 3 times from third command, etc. An average number of commands (SCSI READs or Unix read()s) executed per second is also output.</dd> 
<dt><b>verbose</b>=<i>VERB</i></dt> 
<dd>as <i>VERB</i> increases so does the amount of debug output sent to stderr. Default value is zero which yields the minimum amount of debug output. A value of 1 reports extra information that is not repetitive.</dd> 
<dt><b>--help</b></dt> 
<dd>Output the usage message then exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output the version string then exit.</dd>
</dl> <h2>NOTES</h2>
<p>Various numeric arguments (e.g. <i>SKIP</i>) may include multiplicative suffixes or be given in hexadecimal. See the &quot;NUMERIC ARGUMENTS&quot; section in the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p>
<p>Data usually gets to the user space in a 2 stage process: first the SCSI adapter DMAs into kernel buffers and then the sg driver copies this data into user memory. This is called &quot;indirect IO&quot; and there is a &quot;dio&quot; option to select &quot;direct IO&quot; which will DMA directly into user memory. Due to some issues &quot;direct IO&quot; is disabled in the sg driver and needs a configuration change to activate it. This is typically done with &quot;echo 1 &gt; /sys/module/sg/parameters/allow_dio&quot;. An alternate way to avoid the 2 stage copy is to select memory mapped IO with 'mmap=1'.</p> <h2>SIGNALS</h2>
<p>The signal handling has been borrowed from dd: SIGINT, SIGQUIT and SIGPIPE output the number of remaining blocks to be transferred; then they have their default action. SIGUSR1 causes the same information to be output yet the copy continues. All output caused by signals is sent to stderr.</p> <h2>EXAMPLES</h2>
<p>Let us assume that /dev/sg0 is a disk and we wish to time the disk's cache performance.</p>
<p> <br/> sg_read if=/dev/sg0 bs=512 count=1MB mmap=1 time=2</p>
<p>This command will continually read 128 512 byte blocks from block 0. The &quot;128&quot; is the default value for 'bpt' while &quot;block 0&quot; is chosen because the 'skip' argument was not given. This will continue until 1,000,000 blocks are read. The idea behind using 'time=2' is that the first 64 KiB read operation will involve reading the magnetic media while the remaining read operations will &quot;hit&quot; the disk's cache. The output of third command will look like this:</p>
<p> <br/> time from second command to end was 4.50 secs, 113.70 MB/sec <br/> Average number of READ commands per second was 1735.27 <br/> 1000000+0 records in, SCSI commands issued: 7813</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_read is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2019 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>To time streaming media read or write time see <b>sg_dd</b> is in the sg3_utils package and <b>ddpt</b> in a package of the same name. The lmbench package contains <b>lmdd</b> which is also interesting. <b><a href="/docs/linux/man/8-raw/">raw</a>(8), <a href="/docs/linux/man/1-dd/">dd</a>(1)</b></p>
