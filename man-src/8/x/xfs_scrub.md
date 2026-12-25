---
title: "xfs_scrub(8)"
name: "xfs_scrub"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_scrub/"
description: "xfs_scrub – check and repair the contents of a mounted XFS filesystem"
---

<p>xfs_scrub – check and repair the contents of a mounted XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_scrub [ -abCeMmnpTvx ] mount-point
  
  xfs_scrub -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_scrub</b> attempts to check and repair all metadata in a mounted XFS filesystem.</p>
<p><b>xfs_scrub</b> asks the kernel to scrub all metadata objects in the filesystem. Metadata records are scanned for obviously bad values and then cross-referenced against other metadata. The goal is to establish a reasonable confidence about the consistency of the overall filesystem by examining the consistency of individual metadata records against the other metadata in the filesystem. Damaged metadata can be rebuilt from other metadata if there exists redundant data structures which are intact.</p>
<p>Filesystem corruption and optimization opportunities will be logged to the standard error stream. Enabling verbose mode will increase the amount of status information sent to the output.</p>
<p>If the kernel scrub reports that metadata needs repairs or optimizations and the user does not pass <b>-n</b> on the command line, this program will ask the kernel to make the repairs and to perform the optimizations. See the sections about optimizations and repairs for a list of optimizations and repairs known to this program. The kernel may not support repairing or optimizing the filesystem. If this is the case, the filesystem must be unmounted and <b><a href="/docs/linux/man/8-xfs_repair/">xfs_repair</a></b>(8) run on the filesystem to fix the problems.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> errors</i></dt> 
<dd>Abort if more than this many errors are found on the filesystem.</dd> 
<dt><b>-b</b></dt> 
<dd>Run in background mode. If the option is specified once, only run a single scrubbing thread at a time. If given more than once, an artificial delay of 100us is added to each scrub call to reduce CPU overhead even further.</dd> 
<dt><b>-C</b><i> fd</i></dt> 
<dd>This option causes xfs_scrub to write progress information to the specified file description so that the progress of the filesystem check can be monitored. If the file description is a tty, a fancy progress bar is rendered. Otherwise, a simple numeric status dump compatible with the <b>fsck -C</b> format is output.</dd> 
<dt><b>-e</b></dt> 
<dd>Specifies what happens when errors are detected. If <i>shutdown</i> is given, the filesystem will be taken offline if errors are found. If <i>continue</i> is given, no action is taken if errors are found; this is the default behavior.</dd> 
<dt><b>-k</b></dt> 
<dd>Do not call TRIM on the free space.</dd> 
<dt><b>-M</b><i> real-mount-point</i></dt> 
<dd>Open the this path for issuing scrub system calls to the kernel. The positional <i>mount-point</i> parameter will be used for displaying informational messages and logging. This parameter exists to enable process sandboxing for service mode.</dd> 
<dt><b>-m</b><i> file</i></dt> 
<dd>Search this file for mounted filesystems instead of /etc/mtab.</dd> 
<dt><b>-n</b></dt> 
<dd>Only check filesystem metadata. Do not repair or optimize anything.</dd>
</dl>
<p><b>-o</b> <i>subopt</i>[<b>=</b><i>value</i>] Override what the program might conclude about the filesystem if left to its own devices.</p>
<dl> 
 
<dd>The <i>subopt</i>ions supported are:</dd>
</dl> <dl> 
<dt><b>autofsck</b></dt> 
<dd>Decide the operating mode from the value of the <i>autofsck</i> filesystem property. See the <b>filesystem properties</b> section for more details.</dd> 
<dt><b>fstrim_pct=</b><i>percentage</i></dt> 
<dd>To constrain the amount of time spent on fstrim activities during phase 8, this program tries to balance estimated runtime against completeness of the trim. In short, the program avoids small trim requests to save time. <p>During phase 7, a log-scale histogram of free space extents is constructed. At the start of phase 8, a CDF is computed in decreasing order of extent length from the histogram buckets. A point corresponding to the fstrim percentage target is chosen from the CDF and mapped back to a histogram bucket. Free space extents at least as long as the bucket size are trimmed. Smaller extents are ignored.</p> <p>By default, the percentage threshold is 99%.</p> </dd> 
<dt><b>iwarn</b></dt> 
<dd>Treat informational messages as warnings. This will result in a nonzero return code, and a higher logging level.</dd>
</dl> <dl> 
<dt><b>-p</b></dt> 
<dd>Only optimize filesystem metadata. If repairs are required, report them and exit.</dd> 
<dt><b>-T</b></dt> 
<dd>Print timing and memory usage information for each phase.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode, which prints periodic status updates.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd> 
<dt><b>-x</b></dt> 
<dd>Read all file data extents to look for disk errors. <b>xfs_scrub</b> will issue O_DIRECT reads to the block device directly. If the block device is a SCSI disk, it will instead issue READ VERIFY commands directly to the disk. If media errors are found, the error report will include the disk offset, in bytes. If the media errors affect a file, the report will also include the inode number and file offset, in bytes. These actions will confirm that all file data blocks can be read from storage.</dd>
</dl> <h2>OPTIMIZATIONS</h2>
<p>Optimizations supported by this program include, but are not limited to:</p>
<dl> 
<dt>•</dt> 
<dd>Instructing the underlying storage to discard unused extents via the <b>TRIM</b> ioctl.</dd> 
<dt>•</dt> 
<dd>Updating secondary superblocks to match the primary superblock.</dd> 
<dt>•</dt> 
<dd>Turning off shared block write checks for files that no longer share blocks.</dd>
</dl> <h2>REPAIRS</h2>
<p>Repairs are performed by calling into the kernel. This limits the scope of repair activities to rebuilding primary data structures from secondary data structures, or secondary structures from primary structures. The existence of secondary data structures may require features that can only be turned on from <b>mkfs.xfs</b>(8). If errors cannot be repaired, the filesystem must be unmounted and <b><a href="/docs/linux/man/8-xfs_repair/">xfs_repair</a></b>(8) run. Repairs supported by the kernel include, but are not limited to:</p>
<dl> 
<dt>•</dt> 
<dd>Reconstructing extent allocation data.</dd> 
<dt>•</dt> 
<dd>Rebuilding free space information.</dd> 
<dt>•</dt> 
<dd>Rebuilding inode indexes.</dd> 
<dt>•</dt> 
<dd>Fixing minor corruptions of inode records.</dd> 
<dt>•</dt> 
<dd>Recalculating reference count information.</dd> 
<dt>•</dt> 
<dd>Reconstructing reverse mapping data from primary extent allocation data.</dd> 
<dt>•</dt> 
<dd>Scheduling a quotacheck for the next mount.</dd>
</dl>
<p>If corrupt metadata is successfully repaired, this program will log that a repair has succeeded instead of a corruption report.</p> <h2>FILESYSTEM PROPERTIES</h2>
<p>System administrators can convey their preferences for scrubbing of a particular filesystem by setting the filesystem property <b>autofsck</b> via the <b>xfs_property</b>(8) command on the filesystem. These preferences will be honored if the <b>-o autofsck</b> option is specified.</p>
<p>Recognized values for the <b>autofsck</b> property are:</p> <dl> 
<dt><i>none</i></dt> 
<dd>Do not scan the filesystem at all.</dd> 
<dt><i>check</i></dt> 
<dd>Scan and report corruption and opportunities for optimization, but do not change anything.</dd> 
<dt><i>optimize</i></dt> 
<dd>Scan the filesystem and optimize where possible. Report corruptions, but do not fix them.</dd> 
<dt><i>repair</i></dt> 
<dd>Scan the filesystem, fix corruptions, and optimize where possible.</dd>
</dl> <p>If the property is not set, the default is <i>check</i> if the filesystem has either reverse mapping btrees or parent pointers enabled, or <i>none</i> otherwise.</p>
 <h2>EXIT CODE</h2>
<p>The exit code returned by <b>xfs_scrub</b> is the sum of the following conditions: <br/> 0	- No errors <br/> 1	- File system errors left uncorrected <br/> 2	- File system optimizations possible <br/> 4	- Operational error <br/> 8	- Usage or syntax error</p> <h2>CAVEATS</h2>
<p><b>xfs_scrub</b> is an immature utility! Do not run this program unless you have backups of your data! This program takes advantage of in-kernel scrubbing to verify a given data structure with locks held and can keep the filesystem busy for a long time. The kernel must be new enough to support the SCRUB_METADATA ioctl.</p>
<p>If errors are found and cannot be repaired, the filesystem must be unmounted and repaired.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xfs_repair/">xfs_repair</a></b>(8).</p>
