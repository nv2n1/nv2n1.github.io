---

title: "dvdisaster(1)"
name: "dvdisaster"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvdisaster/"
description: "DVDISASTER – data loss/scratch/aging protection for optical media"
---

<p>DVDISASTER – data loss/scratch/aging protection for optical media</p>
 <h2>SYNOPSIS</h2>
<pre><code>dvdisaster [-r|-c|-f|-s|-t[q]|-u] [-d device] [-p prefix] [-i image] [-e eccfile] [-o file|image] [-a method-list] [-j n] [-n n%] [-m n] [-v] [-x n] [--adaptive-read] [--auto-suffix] [--cache-size n] [--dao] [--defective-dump d] [--driver d] [--eject] [--encoding-algorithm n] [--encoding-io-strategy n] [--fill-unreadable n] [--ignore-fatal-sense] [--ignore-iso-size] [--internal-rereads n] [--medium-info] [--no-progress] [--old-ds-marker] [--prefetch-sectors n] [--raw-mode n] [--read-attempts n-m] [--read-medium n] [--read-raw] [--regtest] [--resource-file n] [--speed-warning n] [--spinup-delay n] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>DVDISASTER</b> provides a margin of safety against data loss on optical media caused by scratches or aging media. It creates error correction data which is used to recover unreadable sectors if the disc becomes damaged at a later time.</p>
 <h2>TYPICAL USAGE</h2>
<dl> 
<dt><b>dvdisaster</b> <b>-d</b> <i>/dev/hdc</i> <b>-s</b></dt> 
<dd>Scans the medium in drive <i>/dev/hdc</i> for errors.</dd> 
<dt><b>dvdisaster</b> <b>-d</b> <i>/dev/hdc</i> <b>-i</b> <i>medium.iso</i> <b>-r</b></dt> 
<dd>Reads an image from drive <i>/dev/hdc</i> into the file <i>medium.iso</i>.</dd> 
<dt><b>dvdisaster</b> <b>-d</b> <i>/dev/hdc</i> <b>-i</b> <i>medium.iso</i> <b>--read-raw</b> <b>-r</b></dt> 
<dd>Creates an image as described above. Each sector's integrity is verified by using its EDC and L-EC raw data. Only possible for CD media; otherwise the <b>--read-raw</b> option is silently ignored.</dd> 
<dt><b>dvdisaster</b> <b>-d</b> <i>/dev/hdc</i> <b>-i</b> <i>medium.iso</i> <b>--read-attempts</b> <i>n-m</i> <b>-r</b></dt> 
<dd>Creates an image as described above. Defective sectors are retried at least <i>n</i> times and at most <i>m</i> times. Recovery of defective CD media may improve when combined with <b>--read-raw</b>.</dd> 
<dt><b>dvdisaster</b> <b>-d</b> <i>/dev/hdc</i> <b>-i</b> <i>medium.iso</i> <b>-e</b> <i>corr.ecc</i> <b>-r</b> <b>--adaptive-read</b></dt> 
<dd>Uses the adaptive reading strategy to read an image from drive <i>/dev/hdc</i> into the file <i>medium.iso</i>. Reading will stop when enough data has been gathered to repair the image using the error correction file <i>corr.ecc</i>.</dd> 
<dt><b>dvdisaster</b> <b>-i</b> <i>medium.iso</i> <b>-e</b> <i>corr.ecc</i> <b>-c</b></dt> 
<dd>Creates an error correction file <i>corr.ecc</i> for the image <i>medium.iso</i>.</dd> 
<dt><b>dvdisaster</b> <b>-i</b> <i>medium.iso</i> <b>-m</b><i>RS02</i><b> </b><b>-n</b><b> </b><i>350000</i><b> </b><b>-c</b><b></b></dt> 
<dd>Augments the image <i>medium.iso</i> with error correction information, expanding the image to no more than <i>350000</i> sectors. If <b>-n</b> is omitted the image will be expanded to the smallest possible medium size (CD, DVD, DVD9). Note the missing blank between <b>-m</b> and <i>RS02</i>.</dd> 
<dt><b>dvdisaster</b> <b>-i</b> <i>medium.iso</i> <b>-e</b> <i>corr.ecc</i> <b>-f</b></dt> 
<dd>Repairs the image file <i>medium.iso</i> using the error correction file <i>corr.ecc</i>.</dd> 
<dt><b>dvdisaster</b> <b>-i</b> <i>medium.iso</i> <b>-e</b> <i>corr.ecc</i> <b>-t</b></dt> 
<dd>Verifies the image <i>medium.iso</i> with information from the error correction file <i>corr.ecc</i>.</dd> 
<dt><b>NOTE:</b></dt> 
<dd>Omit the <b>-e corr.ecc</b> options when working with augmented images in the examples above.  </dd>
</dl> <h2>OPTIONS</h2>
<p>Action selection (at least one action must be specified):</p>
<dl> 
<dt><b>-r, --read</b></dt> 
<dd>Read the medium image to hard disc. Use -rn-m to read a certain sector range, e.g. -r100-200.</dd> 
<dt><b>-c, --create</b></dt> 
<dd>Create .ecc information for the medium image.</dd> 
<dt><b>-f, --fix</b></dt> 
<dd>Try to fix medium image using .ecc information.</dd> 
<dt><b>-s, --scan</b></dt> 
<dd>Scan the medium for read errors.</dd> 
<dt><b>-t, --test, -tq, --test=q</b></dt> 
<dd>Test integrity of the .iso and .ecc files. When the &quot;q&quot; option is given, only information is output which can be gathered without fully scanning the files.</dd> 
<dt><b>-u, --unlink</b></dt> 
<dd>Delete .iso files (when other actions complete).</dd>
</dl>
<p>Drive and file specification:</p>
<dl> 
<dt><b>-d, --device device</b></dt> 
<dd>read from given device (default: /dev/cdrom).</dd> 
<dt><b>-p, --prefix prefix</b></dt> 
<dd>prefix of .iso/.ecc file (default: medium.* ).</dd> 
<dt><b>-i, --image imagefile</b></dt> 
<dd>name of image file (default: medium.iso).</dd> 
<dt><b>-e, --ecc eccfile</b></dt> 
<dd>name of parity file (default: medium.ecc).</dd> 
<dt><b>-o, --ecc-target file|image</b></dt> 
<dd>Specifies whether RS03 should create error correction files or augmented images (default: image).</dd> 
<dt>Tweaking options (see manual before using!):</dt> 
 
<dt><b>-a, --assume method1,method2,...</b></dt> 
<dd>Assumes that the image is augmented with one of the given methods. This enables an exhaustive search for method signatures and might be helpful for detecting error correction information on damaged media. If the image does not contain the specified error correction information, a significant amount of CPU and I/O time may be wasted.</dd>
</dl>
<p>Possible values are RS02 and RS03.</p>
<dl> 
<dt><b>-j, --jump n</b></dt> 
<dd>jump n sectors forward after a read error (default: 16).</dd> 
<dt><b>-n, --redundancy n[unit]</b></dt> 
<dd>Error correction data redundancy. Allowed values depend on the method:  </dd>
</dl>
<p>RS01- and RS03-error correction files</p><p>-n x  creates error correction file with x roots.</p>
<p>-n x% creates error correction file with x percent redundancy.</p>
<p>-n xm creates error correction file of approx. x MiB size.</p> 
<p>RS01 error correction flles additionally support:</p><p>-n normal - optimized codec for 14.3% redundancy/32 roots.</p>
<p>-n high   - optimized codec for 33.5% redundancy/64 roots.</p> 
<p>RS02 images:</p><p>-n CD    augments image suitable for CD media.</p>
<p>-n DVD   augments image suitable for DVD media.</p>
<p>-n DVD9  augments image suitable for DVD9 media.</p>
<p>-n BD    augments image suitable for BD media.</p>
<p>-n BD2   augments image suitable for two layered BD media.</p>
<p>-n BDXL3 augments image suitable for three layered BDXL media.</p>
<p>-n x     augments image using approx. x sectors in total.</p>
<p>-n x%    augments image with approx. x% redundancy.</p>
<p>-n xr    augments image with x roots error correction data.</p> 
<p>RS03 images:</p><p>Setting the redundancy is not possible due to constraints in the format. The codec will automatically choose the size of the smallest fitting medium.</p> 
<dl> 
<dt><b>-m, --method n</b></dt> 
<dd>lists/selects error correction methods (default: RS01).</dd>
</dl>
<p>Possible values are RS01 and RS02.</p>
<dl> 
<dt><b>-v, --verbose n%</b></dt> 
<dd>more diagnostic messages</dd> 
<dt><b>-x, --threads n</b></dt> 
<dd>Use n threads for encoding with the RS03 method. Use 2 or 4 threads for 2 or 4 core processors respectively. On larger machines save one core for housekeeping; e.g. use 7 threads on an eight core machine.</dd> 
<dt><b>--adaptive-read</b></dt> 
<dd>use optimized strategy for reading damaged media.</dd> 
<dt><b>--auto-suffix</b></dt> 
<dd>automatically add .iso and .ecc file suffixes.</dd> 
<dt><b>--cache-size n</b></dt> 
<dd>image cache size in MiB during -c mode (default: 32MiB).</dd> 
<dt><b>--dao</b></dt> 
<dd>assume DAO disc; do not trim image end.</dd> 
<dt><b>--defective-dump d</b></dt> 
<dd>Specifies the sub directory for storing incomplete raw sectors.</dd> 
<dt><b>--driver d (Linux only)</b></dt> 
<dd>Selects between the sg (SG_IO) driver (default setting) and the older cdrom (CDROM_SEND_PACKET) driver for accessing the optical drives. Both drivers should work equally well; however the cdrom driver is known to cause system failures on some ancient SCSI controllers. The older cdrom driver was the default up to and including dvdisaster 0.72.x; if the now pre-selected sg driver changes something to the worse for you please switch back to the older driver using --driver=cdrom.</dd> 
<dt><b>--eject</b></dt> 
<dd>eject medium after successful read.</dd> 
<dt><b>--encoding-algorithm [32bit|64bit|SSE2|AltiVec]</b></dt> 
<dd>This option affects the speed of generating RS03 error correction data. dvdisaster can either use a generic encoding algorithm using 32bit or 64bit wide operations running on the integer unit of the processor, or use processor specific extensions.</dd>
</dl>
<p>Available extensions are SSE2 for x86 based processors and AltiVec on PowerPC processors. These extensions encode with 128bit wide operations and will usually provide the fastest encoding variant. The SSE2/AltiVec algorithms will automatically be selected if the processor supports them and nothing else is specified by this option.</p>
<dl> 
<dt><b>--encoding-io-strategy [readwrite|mmap]</b></dt> 
<dd>This option controls how dvdisaster performs its disk I/O while creating error correction data with RS03. Try both options and see which performs best on your hardware setting.</dd>
</dl>
<p>The &quot;readwrite&quot; option activates dvdisaster's own I/O scheduler which reads and writes image data using normal file I/O. The advantage of this scheme is that dvdisaster knows exactly which data needs to be cached and preloaded; the disadvantage is that all data needs to be copied between the kernel and dvdisaster's own buffers. Usually, this I/O scheme works best on slow storage with high latency and seek times; e.g. on all storage involving spinning platters. The &quot;mmap&quot; option uses the kernel's memory mapping scheme for direct access to the image file. This has the advantage of minimal overhead, but may be adversely affected by poor caching and preloading decisions made by the kernel (since the kernel does not know what dvdisaster is going to do with the data). This scheme performs well when encoding in a RAM-based file system (such as /dev/shm on Linux) and on very fast media with low latency such as SSDs.</p>
<dl> 
<dt><b>--fill-unreadable n</b></dt> 
<dd>fill unreadable sectors with byte n. Useful for processing images which have been created by other tools. For example, ddrescue fills unreadable sectors with zeros; therefore --fill-unreadable=0 should be used. Please note: Sparse files can not be processed with dvdisaster.</dd> 
<dt><b>--ignore-fatal-sense</b></dt> 
<dd>continue reading after potentially fatal error condition.</dd> 
<dt><b>--ignore-iso-size</b></dt> 
<dd>By default getting the image size from the ISO/UDF filesystem is preferred over querying the drive as most drives report unreliable values.</dd>
</dl>
<p>However in some rare cases the image size recorded in the ISO/UDF filesystem is wrong. Some Linux live CDs may have this problem. If you read back the ISO image from such CDs and its md5sum does not match the advertised one, try re-reading the image with this option turned on.</p>
<p>Do not blindly turn this option on as it will most likely create sub optimal or corrupted ISO images, especially if you plan to use the image for error correction data generation.</p>
<dl> 
<dt><b>--internal-rereads n</b></dt> 
<dd>internal read attempts for defective CD media sectors (default: -1)</dd>
</dl>
<p>The drive firmware usually retries unreadable sectors a few times before giving up and returning a read error. It is more efficient to set this to 0 or 1 and manage read attempts through the --read-attempts parameter. Most drives ignore this setting anyways. Use -1 to leave the drive at its default setting.</p>
<dl> 
<dt><b>--medium-info</b></dt> 
<dd>Prints information about the currently inserted medium.</dd> 
<dt><b>--no-progress</b></dt> 
<dd>Suppresses the progress percentage indicator.</dd> 
<dt><b>--old-ds-marker</b></dt> 
<dd>Marks missing sectors in a manner which is compatible with dvdisaster 0.70 or older.</dd>
</dl>
<p>The default marking method is recommended for dvdisaster 0.72 and later versions. However images marked with the current method can not be processed with older dvdisaster versions as missing sectors would not be recognized in the image.</p><p>Do not process the same image with different settings for this option.</p> <dl> 
<dt><b>--prefetch-sectors n</b></dt> 
<dd>number of sectors to preload during RS03 de-/encoding (default: 32)</dd>
</dl>
<p>Using a value of n uses approx. n MiB of RAM.</p>
<dl> 
<dt><b>--raw-mode n</b></dt> 
<dd>selects raw reading mode for CD media (default: 20)</dd>
</dl>
<p>The recommended mode is 20, which makes the drive apply its built-in error correction to the best possible extent before transferring a defective sector. However some drives can only read defective sectors using mode 21, skipping the last stage of the internal error correction and returning the uncorrected sector instead.</p>
<dl> 
<dt><b>--read-attempts n-m</b></dt> 
<dd>attempts n up to m reads of a defective sector.</dd> 
<dt><b>--read-medium n</b></dt> 
<dd>read the whole medium up to n times.</dd> 
<dt><b>--read-raw</b></dt> 
<dd>performs read in raw mode if possible.</dd> 
<dt><b>--regtest</b></dt> 
<dd>modifies some outputs for better processing with the regression test scripts.</dd> 
<dt><b>--resource-file n</b></dt> 
<dd>Specifies the path to the configuration file (default: $HOME/.dvdisaster)</dd> 
<dt><b>--speed-warning n</b></dt> 
<dd>print warning if speed changes by more than n percent.</dd> 
<dt><b>--spinup-delay n</b></dt> 
<dd>wait n seconds for drive to spin up.</dd> 
<dt><b>--version</b></dt> 
<dd>print version number and some configuration information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Documentation</b> DVDISASTER is documented by its own manual, installed in <i>/usr/share/doc/dvdisaster/manual.pdf</i></p>
 <h2>AUTHOR</h2>
<p>DVDISASTER was written by Carsten Gnoerlich &lt;carsten@dvdisaster.org&gt;. Since version 0.79.7 it is maintained by the dvdisaster development team &lt;support@dvdisaster.org&gt;.</p>

<p>This manual page was written by Daniel Baumann &lt;daniel.baumann@panthera-systems.net&gt;, for the Debian project (but may be used by others). Since version 0.70 it was updated by Carsten Gnoerlich and is currently maintained by the dvdisaster development team.</p>
