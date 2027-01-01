---
title: "lfs_migrate(1)"
name: "lfs_migrate"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs_migrate/"
description: "lfs_migrate – migrate files between Lustre OSTs"
---

<p>lfs_migrate – migrate files between Lustre OSTs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs_migrate</code></td> <td>[<b>-A</b> [<b>-C</b> <i>CAP</i>] [<b>-M</b> <i>MIN_FREE</i>] [<b>-X</b> <i>MAX_FREE ]]</i> [<b>--cp</b>] [<b>--dry-run</b>|<b>-n</b>] [<b>--fid</b>|<b>-F</b> [<b>--lustre-dir</b> <i>LUSTRE_MOUNT_POINT</i>]] [<b>--help</b>|<b>-h</b>] [<b>--no-rsync</b>|<b>--rsync</b>] [<b>--pool</b>|<b>-p</b> <i>POOL</i>] [<b>--quiet</b>|<b>-q</b>] [<b>--restripe</b>|<b>-R</b>] [<b>--stripe-count</b>|<b>-c</b> <i>STRIPE_COUNT</i>] [<b>--stripe-size</b>|<b>-S</b> <i>STRIPE_SIZE ]</i> [<b>--skip</b>|<b>-s</b>] [<b>--verbose</b>|<b>-v</b>] [<b>--yes</b>|<b>-y</b>] [<b>-D</b>] [<b>-0</b>] [<i>FILE</i>|<i>FID</i>|<i>DIR</i>]<i>...</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>WARNING:</b> <b>lfs_migrate</b> is scheduled for removal after Lustre 2.20. Please use <b>lfs-migrate</b>(1) instead.</p>
<p><b>lfs_migrate</b> is a tool to assist migration of files between Lustre OSTs, possibly also restriping the files as it goes. It copies each specified file to a new file, verifies the file contents have not changed, and then replaces the original filename with the new file (either atomically via <b>lfs-migrate</b>(1) on Lustre 2.5 and later, or <b><a href="/docs/linux/man/1-mv/">mv</a></b>(1) on older versions of Lustre). This allows balancing space usage between OSTs, moving files off OSTs that are starting to show hardware problems but are still functional, or OSTs that will be removed from the filesystem.</p>
<p>Files to be migrated can be specified as command-line arguments. If a directory is specified on the command-line then all files within that directory are migrated. If no files are specified on the command-line, then a list of files is read from the standard input, making <b>lfs_migrate</b> suitable for use with <b>lfs-find</b>(1) to locate files on specific OSTs and/or matching other file attributes, or any other tools that generate a list of files.</p>
<p>Any options and arguments not explicitly recognized by <b>lfs_migrate</b> are passed through to the underlying <b>lfs migrate</b> command, see <b>lfs-migrate</b>(1) and <b>lfs-setstripe</b>(1) for a complete list of options.</p>
<p>To maintain backward compatibility, the <b>-n</b> option is used by the script to indicate a dry-run (no modifications made), and is not passed to <b>lfs migrate</b> as the non-block option. To specify non-block, use the long option <b>--non-block</b>.</p>
<p>The current file allocation policies on MDS dictate where the new files are placed, taking into account whether specific OSTs have been disabled on the MDS via <b>lctl</b>(8) (preventing new files from being allocated there), whether some OSTs are overly full (reducing the number of files placed on those OSTs), or if there is a specific default file striping for the target directory (potentially changing the stripe count, stripe size, OST pool, or OST index of a new file).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cp</b></dt> 
<dd>Force use of <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1) to copy files instead of <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1).</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Only print the names of files to be migrated.</dd> 
<dt><b>-D</b></dt> 
<dd>Do not use direct I/O to copy file contents.</dd> 
<dt><b>-F</b>, <b>--fid</b></dt> 
<dd>FID(s) are provided from command line/stdin instead of file path(s). Option <b>--lustre-dir</b>=<b><i>LUSTRE_MOUNT_POINT</i></b> <i>may be specified at the same time.</i></dd> 
<dt><b>--lustre-dir</b>=<b><i>LUSTRE_MOUNT_POINT</i></b></dt> 
<dd>The mount point of Lustre file system on which FID(s) are when <b>--fid</b> is specified. If there is only one mounted Lustre file system, this option is not necessary. This option must be specified together with <b>--fid</b>.</dd> 
<dt><b>-A</b></dt> 
<dd>Automatically determine the stripe count for the file, using the algorithm count = sqrt(filesize_in_GB) + 1. This option may not be specified at the same time as the <b>-c</b> or <b>-R</b> options.</dd> 
<dt><b>-c</b>, <b>--stripe-count</b><i>STRIPE_COUNT</i></dt> 
<dd>Restripe file using the specified <i>STRIPE_COUNT</i>. This option may not be specified at the same time as the <b>-A</b> or <b>-R</b> options.</dd> 
<dt><b>-C</b><i> CAP</i></dt> 
<dd>When <b>-A</b> is set, limit the migrated file to use on each OST at most 1/<i>CAP</i> of the available space of the smallest OST. If this option is not set, a default value of 100 is used, limiting the object size to 1% of available space.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage message.</dd> 
<dt><b>--no-rsync</b></dt> 
<dd>Do not fall back to using rsync if <b>lfs-migrate</b>(1) fails. Cannot be used at the same time as <b>--rsync</b>.</dd> 
<dt><b>-M</b>, <b>--min-free</b><i>MIN_FREE</i></dt> 
<dd>When <b>-A</b> is set, only consider OSTs with free space greater than the <i>MIN_FREE</i> value to be available for migration. The value is specified in KB. If this option is not set, a default of 256MB is used.</dd> 
<dt><b>-p</b>, <b>--pool</b><i>POOL</i></dt> 
<dd>Migrate files to specified pool.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Run quietly (don't print filenames or status).</dd> 
<dt><b>--rsync</b></dt> 
<dd>Force rsync to be used instead of <b>lfs-migrate</b>(1)<b>.</b> May not be used at the same time as <b>--no-rsync</b>.</dd> 
<dt><b>-R</b>, <b>--restripe</b></dt> 
<dd>Restripe file using default directory striping instead of keeping striping. This option may not be specified at the same time as the <b>-A</b>, <b>-c</b>, or <b>-S</b> options. (these options are passed through to <b>lfs migrate</b>, and are therefore not listed here).</dd> 
<dt><b>-s</b>, <b>--skip</b></dt> 
<dd>Skip file data comparison after migrate. Default is to compare migrated file against original to verify correctness.</dd> 
<dt><b>-S</b>, <b>--stripe-size</b><i>STRIPE_SIZE</i></dt> 
<dd>Restripe file using the specified stripe size. This option may not be specified at the same time as the <b>-R</b> option.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show verbose debug messages.</dd> 
<dt><b>-X</b>, <b>--max-free</b><i>MAX_FREE</i></dt> 
<dd>When <b>-A</b> is set, <i>MAX_FREE</i> is the maximum amount of free space that can be considered available for the migration of the file on each OST. The value is specified in KB. This option is useful for testing, by simulating OSTs that are nearly full.</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>Answer 'y' to usage warning without prompt (--rsync only, use with caution).</dd> 
<dt><b>-0</b></dt> 
<dd>Input file names on stdin are separated by a null character.</dd>
</dl> <h2>NOTES</h2>
<p>In versions prior to 2.5, <b>lfs_migrate</b> is <b>not</b> closely integrated with the MDS, and cannot determine whether a file is currently open and/or in-use by other applications or nodes. That makes it <b>UNSAFE</b> for use on files that might be modified by other applications, since the migrated file is only a copy of the current file. This will result in the old file becoming an open-unlinked file, and any modifications to that file will be lost.</p> <h2>EXAMPLES</h2>
<p>To rebalance all files within <i>/testfs/jobs/2011</i>:</p> <pre><b># lfs_migrate /testfs/jobs/2011</b>
</pre> <p>To migrate files within the <i>/testfs</i> filesystem on OST0004 (perhaps because it is much more full than other OSTs), larger than 4GB (because it is more efficient to migrate a few large files than many small ones), and older than two days (to avoid files that are in use) to use auto-restriping for these files, after disabling file creation on testfs-OST0004 (this is needed on all MDS nodes):</p> <pre><b>[   mds]# lctl set_param osp.testfs-OST0004*.max_create_count=0</b>
<b>[client]# lfs find /testfs -obd testfs-OST0004 -size +4G -mtime +2d | lfs_migrate -A</b>
<b>[   mds]# lctl set_param osp.testfs-OST0004*.max_create_count=20000</b>
</pre> <p>To use automatic restriping, and limit the object size per OST to 5% of current free space:</p> <pre><b># lfs_migrate -A -C 20 /testfs/jobs/2011</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs_migrate</b> is part of the <b>lustre</b>(7) filesystem package. Added in release 1.8.4.</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-migrate</b>(1)</p>
