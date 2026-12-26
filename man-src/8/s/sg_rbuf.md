---
title: "sg_rbuf(8)"
name: "sg_rbuf"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_rbuf/"
description: "sg_rbuf – reads data using SCSI READ BUFFER command"
---

<p>sg_rbuf – reads data using SCSI READ BUFFER command</p> <h2>SYNOPSIS</h2>
<p>sg_rbuf [--buffer=EACH] [--dio] [--help] [--mmap] [--quick] [--size=OVERALL] [--verbose] [--version] DEVICE</p><p>sg_rbuf [-b=EACH_KIB] [-d] [-m] [-q] [-s=OVERALL_MIB] [-t] [-v] [-V] DEVICE</p><h2>DESCRIPTION</h2>
<p>This command reads data with the SCSI READ BUFFER command and then discards it. Typically the data being read is from a disk's memory cache. It is assumed that the data is sourced quickly (although this is not guaranteed by the SCSI standards) so that it is faster than reading data from the media. This command is designed for timing transfer speeds across a SCSI transport.</p>
<p>To fetch the data with a SCSI READ BUFFER command and optionally decode it see the sg_read_buffer utility. There is also a sg_write_buffer utility useful for downloading firmware amongst other things.</p>
<p>This utility supports two command line syntaxes, the preferred one is shown first in the synopsis and explained in this section. A later section on the old command line syntax outlines the second group of options.</p>
<p>This is a Linux only utility and only works when <i>DEVICE</i> is an sg device (e.g. &quot;/dev/sg1&quot;). The sg_read_buffer utility has similar functionality and is ported to other OSes and within Linux can use bsg and normal block device names (e.g. &quot;/dev/sdc&quot;).</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--buffer</b>=<i>EACH</i></dt> 
<dd>where <i>EACH</i> is the number of bytes to be transferred by each READ BUFFER command. The default is the actual available buffer size returned by the READ BUFFER (descriptor) command. The maximum is the same as the default, hence this argument can only be used to reduce the size of each transfer to less than the device's actual available buffer size.</dd> 
<dt><b>-d</b>, <b>--dio</b></dt> 
<dd>use direct IO if available. This option is only available if the <i>DEVICE</i> is a sg driver device node (e.g. /dev/sg1). In this case the sg driver will attempt to configure the DMA from the SCSI adapter to transfer directly into user memory. This will eliminate the copy via kernel buffers. If not available then this will be reported and indirect IO will be done instead.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print usage message then exit.</dd> 
<dt><b>-m</b>, <b>--mmap</b></dt> 
<dd>use memory mapped IO if available. This option is only available if the <i>DEVICE</i> is a sg driver device node (e.g. /dev/sg1). In this case the sg driver will attempt to configure the DMA from the SCSI adapter to transfer directly into user memory. This will eliminate the copy via kernel buffers.</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>Switch to older style options. Please use as first option.</dd> 
<dt><b>-q</b>, <b>--quick</b></dt> 
<dd>only transfer the data into kernel buffers (typically by DMA from the SCSI adapter card) and do not move it into the user space. This option is only available if the <i>DEVICE</i> is a sg driver device node (e.g. /dev/sg1).</dd> 
<dt><b>-s</b>, <b>--size</b>=<i>OVERALL</i></dt> 
<dd>where <i>OVERALL</i> is the size of total transfer in bytes. The default is 200 MiB (200*1024*1024 bytes). The actual number of bytes transferred may be slightly less than requested since all transfers are the same size (and an integer division is involved rounding towards zero).</dd> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>times the bulk data transfer component of this command. The elapsed time is printed out plus a MB/sec calculation. In this case &quot;MB&quot; is 1,000,000 bytes. The gettimeofday() system call is used internally for the time calculation.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print out version string then exit.</dd>
</dl> <h2>NOTES</h2>
<p>This command is typically used on modern SCSI disks which have a RAM cache in their drive electronics. If no IO to the magnetic media, or slower devices like flash RAM, is involved then the disk may be able to source data fast enough to saturate the bandwidth of the SCSI transport. The bottleneck may then be the DMA element in the HBA, the Linux drivers or the host machine's hardware (e.g. speed of RAM).</p>
<p>Various numeric arguments (e.g. <i>OVERALL</i>) may include multiplicative suffixes or be given in hexadecimal. See the &quot;NUMERIC ARGUMENTS&quot; section in the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>EXAMPLES</h2>
<p>On the test system /dev/sg0 corresponds to a fast disk on a U2W SCSI bus (max 80 MB/sec). The disk specifications state that its cache is 4 MB. <br/> $ time ./sg_rbuf /dev/sg0 <br/> READ BUFFER reports: buffer capacity=3434944, <br/> offset boundary=6 <br/> Read 200 MiB (actual 199 MiB, 209531584 bytes), <br/> buffer size=3354 KiB <br/> real 0m5.072s, user 0m0.000s, sys 0m2.280s</p>
<p>So that is approximately 40 MB/sec at 40 % utilization. Now with the addition of the &quot;-q&quot; option this throughput improves and the utilization drops to 0%. <br/> $ time ./sg_rbuf -q /dev/sg0 <br/> READ BUFFER reports: buffer capacity=3434944, <br/> offset boundary=6 <br/> Read 200 MiB (actual 199 MiB, 209531584 bytes), <br/> buffer size=3354 KiB <br/> real 0m2.784s, user 0m0.000s, sys 0m0.000s</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_rbuf is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>OLDER COMMAND LINE OPTIONS</h2>
<p>The options in this section were the only ones available prior to sg3_utils version 1.23 . Since then this utility defaults to the newer command line options which can be overridden by using <i>--old</i> (or <i>-O</i>) as the first option. See the ENVIRONMENT VARIABLES section for another way to force the use of these older command line options.</p>
<dl> 
<dt><b>-b</b>=<i>EACH_KIB</i></dt> 
<dd>where <i>EACH_KIB</i> is the number of Kilobytes (i.e. 1024 byte units) to be transferred by each READ BUFFER command. Similar to the <i>--buffer=EACH</i> option in the main description but the units are different.</dd> 
<dt><b>-d</b></dt> 
<dd>use direct IO if available. Equivalent to the <i>--dio</i> option in the main description.</dd> 
<dt><b>-m</b></dt> 
<dd>use memory mapped IO if available. Equivalent to the <i>--mmap</i> option in the main description.</dd> 
<dt><b>-N</b>, <b>--new</b></dt> 
<dd>Switch to the newer style options.</dd> 
<dt><b>-q</b></dt> 
<dd>only transfer the data into kernel buffers (typically by DMA from the SCSI adapter card) and do not move it into the user space. Equivalent to the <i>--quick</i> option in the main description.</dd> 
<dt><b>-s</b>=<i>OVERALL_MIB</i></dt> 
<dd>where <i>OVERALL_MIB</i> is the size of total transfer in Megabytes (1048576 bytes). Similar to the <i>--size=OVERALL</i> option in the main description but the units are different.</dd> 
<dt><b>-t</b></dt> 
<dd>times the bulk data transfer component of this command. Equivalent to the <i>--time</i> option in the main description.</dd> 
<dt><b>-v</b></dt> 
<dd>increase level of verbosity. Can be used multiple times.</dd> 
<dt><b>-V</b></dt> 
<dd>print out version string then exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since sg3_utils version 1.23 the environment variable SG3_UTILS_OLD_OPTS can be given. When it is present this utility will expect the older command line options. So the presence of this environment variable is equivalent to using <i>--old</i> (or <i>-O</i>) as the first command line option.</p> <h2>AUTHOR</h2>
<p>Written by Douglas Gilbert</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2017 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_read_buffer, sg_write_buffer, sg_test_rwbuf(all in sg3_utils)</b></p>
