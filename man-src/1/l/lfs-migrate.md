---
title: "lfs-migrate(1)"
name: "lfs-migrate"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-migrate/"
description: "lfs-migrate – migrate files or directories between MDTs or OSTs."
---

<p>lfs-migrate – migrate files or directories between MDTs or OSTs.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs migrate</code></td> <td>[<b>-h</b>] [<b>-v</b>] [<b>-A</b> [<b>-K</b> <i>CAP</i>] [<b>-M</b> <i>MIN_FREE</i>] [<b>-X</b> <i>MAX_FREE ]]</i> [<i>SETSTRIPE_OPTIONS</i> ... ] <i>FILES_FROM</i></td> </tr>
</table><table> <tr> <td><code>lfs migrate</code></td> <td><b>-m</b> <i>START_MDT_INDEX</i> [<b>-cdHv</b>] <i>DIRECTORY</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Migrate OST objects between OSTs for the file(s) specified by <i>FILES_FROM</i>, or with <b>-m</b> migrate <i>DIRECTORY</i> and all inodes/subdirectories therein to other MDTs (recursively by default).</p>
 <h2>OPTIONS</h2> <h3>OST MIGRATE OPTIONS</h3>
<p>The <b>lfs migrate</b> command can be used for moving files from one (or more) OSTs to other OSTs (e.g. for space balancing between OSTs, or to evacuate an OST for hardware reasons), to change the stripe count or other layout parameters of a file (e.g. to increase the bandwidth of a file by striping it over multiple OSTs), or to move the file between different classes of storage (e.g. SSD vs. HDD OSTs, or local vs. remote OSTs in different pools).</p>
<p><i>FILES_FROM</i> may be:</p>
<dl> 
<dt><i>FILENAME</i> [...]</dt> 
<dd>File names are listed on command line. Multiple file names are separated by space char.</dd> 
<dt><b>-0</b>, <b>--null</b></dt> 
<dd>Read file names from stdin by default. Each file name is followed by a NUL char. Usually is used after a pipeline from <b>lfs find --print0</b> command.</dd> 
<dt><b>--files-from</b>=<b><i>LIST_FILE</i></b></dt> 
<dd>Read file names from file <i>LIST_FILE</i>. One line for each file name. If <i>LIST_FILE</i> is <b>-</b>, read filenames from standard input. If <b>--null</b> is also specified, file names are separated by a NUL char in the input.</dd>
</dl>
<p>In OST object migration mode, the command supports the same <i>SETSTRIPE_OPTIONS</i> listed in <b>lfs-setstripe</b>(1) to specify the layout of the target file. The migrate command differs from <b>lfs setstripe</b> in that <b>lfs migrate</b> will copy the data from the existing file(s) using the new layout parameters to the new OST(s). In contrast, <b>lfs setstripe</b> is used for creating new (empty) files with the specified layout. For OST object migration, there are additional options available:</p>
<p>If setstripe is restricted to specified users, this also applies to <b>lfs migrate.</b> See <b>lfs-setstripe</b>(1) for details.</p>
<dl> 
<dt><b>-A</b></dt> 
<dd>Automatically determine the stripe count for the file, using the algorithm count = sqrt(filesize_in_GB) + 1. This option may not be specified at the same time as the <b>-c</b> or <b>-R</b> options.</dd> 
<dt><b>-K</b><i> CAP</i></dt> 
<dd>When <b>-A</b> is set, limit the migrated file to use on each OST at most 1/<i>CAP</i> of the available space of the smallest OST. If this option is not set, a default value of 100 is used, limiting the object size to 1% of available space.</dd> 
<dt><b>-b</b>, <b>--block</b></dt> 
<dd>Block access to the file by other applications during data migration (default). This prevents other processes from accessing the file during migration, which prevents data data writes to the old file objects from being lost. This should be used if an OST needs to be completely emptied prior to its removal, to ensure all requested files are migrated off the OST.</dd> 
<dt><b>-D</b>, <b>--non-direct</b></dt> 
<dd>Do <b>not</b> use <b>O_DIRECT</b> read and write operations when migrating a file. The <b>O_DIRECT</b> option avoids data copy from kernel buffers into userspace, which can impose CPU and memory overhead on the copy operation, but makes read and write operations synchronous. Using the <b>--non-direct</b> option uses buffered read/write operations, which may improve migration speed at the cost of more CPU and memory overhead.</dd>
<dd>This option cannot be used on encrypted files when the encryption key is not available. It will result in <b>-ENOKEY</b>.</dd></dl>
<dl> 
<dt><b>-F</b>, <b>--fid</b></dt> 
<dd>FID(s) are provided from command line/stdin/ <i>LIST_FILE</i> instead of file path(s). Option <b>--lustre-dir</b>=<b><i>LUSTRE_MOUNT_POINT</i></b> <i>may be specified at the same time.</i></dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>--lustre-dir</b>=<b><i>LUSTRE_MOUNT_POINT</i></b></dt> 
<dd>The mount point of Lustre file system on which FIDs are. If there is only one mounted Lustre file system, this option is not necessary. This option must be specified together with <b>--fid</b>.</dd> 
<dt><b>-M</b>, <b>--min-free</b><i>MIN_FREE</i></dt> 
<dd>When <b>-A</b> is set, only consider OSTs with free space greater than the <i>MIN_FREE</i> value to be available for migration. The value is specified in KB. If this option is not set, a default of 256MB is used.</dd> 
<dt><b>-X</b>, <b>--max-free</b><i>MAX_FREE</i></dt> 
<dd>When <b>-A</b> is set, <i>MAX_FREE</i> is the maximum amount of free space that can be considered available for the migration of the file on each OST. The value is specified in KB. This option is useful for testing, by simulating OSTs that are nearly full.</dd> 
<dt><b>-n</b>, <b>--non-block</b></dt> 
<dd>Abort migration if concurrent file access is detected. This can be used with OST space balancing migration to avoid interfering with file access by applications if there is not a requirement to migrate any particular file to the new layout.</dd> 
<dt><b>--restripe</b></dt> 
<dd>Restripe the file using the default directory striping layout. This option copies the default layout from the parent directory and applies it to the file being migrated. This option may not be specified at the same time as the <b>-c</b> or <b>-S</b> or <b>-p</b> or <b>-A</b> or <b>-E</b> options.</dd> 
<dt><b>--stats</b></dt> 
<dd>This option enables progress updates every 5 seconds, in YAML format.</dd> 
<dt><b>--stats-interval</b>=<i>STATS_INTERVAL</i></dt> 
<dd>This option enables progress updates every <i>STATS_INTERVAL</i> seconds, in YAML format.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print each filename as it is migrated.</dd> 
<dt><b>-W</b>, <b>--bandwidth-limit</b>, <b>--bandwidth</b> <i>BANDWIDTH_MB</i>[<b>MG</b>]</dt> 
<dd>Limit the read and write bandwidth a migrate job consumes to no more than <i>BANDWIDTH_MB</i> MiB/s. An optional suffix can be used to specify units in <b>M</b>ebibytes or <b>G</b>ibibytes per second.</dd>
</dl> <h3>MDT MIGRATE OPTIONS</h3>
<dl> 
<dt><b>-m</b>, <b>--mdt-index=<i>MDT_INDEX</i></b><i>[,</i><b><i></i><i>MDT_INDEX</i></b><i>,...]</i></dt> 
<dd>The specified <i>DIRECTORY</i> <b>and (by default) all subdirectories and inodes</b> will be migrated to the MDT with the specified <i>MDT_INDEX</i>. This is useful if new MDTs have been added to a filesystem and existing user or project directories should be migrated off old MDTs to balance the space usage and future metadata workload. If <i>MDT_INDEX</i> is -1, the MDT index will be selected to balance by free space and inodes among available MDTs. If multiple <i>MDT_INDEX</i> values are specified in a comma-separated list, then all subdirectories will be <b>striped</b> across all of the specified MDT indices as if an equivalent <b>-c</b><i>N</i> option were given. This is typically <b>NOT</b> what you want to do.</dd> 
<dt><b>-c</b>, <b>--mdt-count=</b><i>COUNT</i></dt> 
<dd>All directories and subdirectories in the tree will be striped across <i>COUNT</i> MDTs, always using <i>MDT_INDEX</i> as the primary MDT for the directory. If <i>MDT_INDEX is</i> <b>-1</b> then <i>COUNT</i> directory stripes will be chosen from MDTs proportional to the amount of free inodes and space on each MDT. If multiple <i>MDT_INDEX</i> values are specified in a comma-separated list, then the number of specified <i>MDT_INDEX</i> values must match <i>COUNT</i>.</dd> 
<dt><b>-C</b>, <b>--mdt-overcount=</b><i>COUNT</i></dt> 
<dd>The number of directory stripes to create, creating &gt; 1 stripe per MDT if <i>COUNT</i> exceeds the number of MDTs in the file system. <b>0</b> means to use the filesystem-wide default stripe count (default 1), and <b>range -1 to -5</b> means to stripe over all available MDTs in multiple of MDT count. For example, <b>-1</b> means one stripe per MDT, <b>-2</b> means two stripes per MDT, and so on. The maximum is 5 stripes per MDT. This allows a single directory to more fully use the capability of each MDT.</dd> 
<dt><b>-d</b>, <b>--directory</b></dt> 
<dd>Only migrate the specified <i>DIRECTORY</i> and the non-directory inodes that are directly located within it. Similar to '<b>ls -d</b>' and '<b>lfs getstripe -d</b>'.</dd> 
<dt><b>--clear-fixed</b></dt> 
<dd>Do not set LMV_HASH_FLAG_FIXED upon migrating the directory. It allows a striped dir with only one stripe to be converted to a plain directory.</dd> 
<dt><b>-H</b>, <b>--mdt-hash=</b><i>HASH_TYPE</i></dt> 
<dd>Use <i>HASH_TYPE</i> for the new directory layout.</dd>
</dl> <dl> 
<dt><b>all_char (type 1)</b></dt> 
<dd>Sum of ASCII characters modulo number of MDTs. This provides weak hashing of the filename, and is suitable for only testing or when the input is known to have perfectly uniform distribution (e.g. sequential numbers).</dd> 
<dt><b>fnv_1a_64 (type 2)</b></dt> 
<dd>Fowler-Noll-Vo (FNV-1a) hash algorithm. This provides reasonably uniform, but not cryptographically strong, hashing of the filename. (default)</dd> 
<dt><b>crush (type 3)</b></dt> 
<dd>CRUSH hash algorithm. This is a consistent hash algorithm, so minimum sub files need to relocate during directory restripe.</dd> 
<dt><b>crush2 (type 4)</b></dt> 
<dd>CRUSH hash algorithm (as above), with optimizations that allow temporary names created by the <i><a href="/docs/linux/man/3-mktemp/">mktemp</a></i>(3) family of functions to have both temporary and final names hash to the same MDT index. This allows renaming the temporary name to the final name without creating a remote directory entry or doing a cross-MDT rename (e.g. <b>test_foo.XXXXXX</b> or <b>.test_foo.XXXXXXXXXX</b> is on the same MDT as <b>test_foo</b>).</dd>
</dl> <h3>NOTES</h3>
<p>Only the root user can migrate directories. Files that have been archived by HSM or are currently opened will fail to migrate, user can run the same migrate command again to finish migration when files are ready. Both inode and directory entry will be migrated. During migration directory and sub files can be accessed like normal ones, but the migration itself cannot be interrupted.</p>
<p>It is not currently possible to migrate files with an <b>mdt</b> component (Data-on-MDT, DoM). If it is necessary to migrate such files off a particular MDT, they must first be migrated to have a non-DoM file layout and then the inodes migrated separately. See <b>EXAMPLES</b> for details on how to migrate DoM files between MDTs.</p> <h3>WARNING</h3>
<p>Each migrated file or directory will have a new FID, and hence a new inode number. As a consequence, files archived by Lustre HSM that depend on the FID as the identifier in the HSM archive cannot currently be migrated. Having a new inode number may also cause backup tools to consider the migrated file(s) to be a new, and cause them to be backed up again.</p> <h2>EXAMPLES</h2>
<p>This migrates the data in <b>file1</b> into a new layout with 2 stripes:</p> <pre><b># lfs migrate -c 2 /mnt/lustre/file1</b></pre> 
<p>This migrates <b>file2</b> using automatic striping (stripe count calculated based on file size):</p> <pre><b># lfs migrate -A /mnt/lustre/file2</b></pre> 
<p>This migrates <b>file3</b> using automatic striping with custom capacity limits (5% of OST space):</p> <pre><b># lfs migrate -A -K 20 /mnt/lustre/file3</b></pre> 
<p>This migrates the data in <b>file2</b> into a three component composite layout (number of stripes depends on file size):</p> <pre><b># lfs migrate -E 256M -c 1 -E 16G -c 4 -E eof -c 40 /mnt/lustre/file2</b></pre> 
<p>Recursively move the subdirectories and inodes contained in directory <b>remotedir</b> from its current MDT to a 2-striped directory on MDT0000 and MDT0002. The <b>testremote</b> directory and all of its subdirectories will be striped across both MDTs:</p> <pre><b># lfs migrate -m 0,2 testremote</b></pre> 
<p>Move <b>./testremote</b> and the first level of sub files from their current MDT to the MDT with index 0 and 2. Different from above case, the layout of subdirectories under <b>./testremote</b> won't be changed:</p> <pre><b># lfs migrate -m 0,2 -d ./testremote</b></pre> 
<p>Set a default PFL layout (without any DoM component) on the directory <b>topdir</b>:</p> <pre><b># lfs setstripe -E 256M -c 1 -E 16G -c 4 -E eof -c 40 topdir</b></pre> 
<p>then find and migrate all regular files that have an <b>mdt</b> component to copy the default layout from the specified <b>topdir</b>:</p> <pre><b># lfs find dir -type f -L mdt -0 | lfs migrate -0 --copy topdir</b></pre> 
<p>and finally migrate the directory <b>topdir</b> and all files and subdirectories in that tree to MDT0002. This allows migrating files with DoM components off an MDT:</p> <pre><b># lfs migrate -m 2 topdir</b></pre>  <h2>AVAILABILITY</h2>
<p>The <b>lfs migrate</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lfs</b>(1), <b>lfs-getdirstripe</b>(1), <b>lfs-mkdir</b>(1), <b>lfs-setdirstripe</b>(1), <b>lfs-setstripe</b>(1)</p>
