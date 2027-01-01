---
title: "lfs-mirror-extend(1)"
name: "lfs-mirror-extend"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-extend/"
description: "lfs-mirror-extend – add mirror(s) to an existing file"
---

<p>lfs-mirror-extend – add mirror(s) to an existing file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror extend</code></td> <td>[<b>--bandwidth</b>|<b>--bandwidth-limit</b>|<b>-W <i>BANDWIDTH_MB</i></b><i>[</i><b><i>MG</i></b><i>]]</i> [<b>--fid</b>|<b>-F</b> [<b>--lustre-dir</b>=<b><i>LUSTRE_MOUNT_POINT</i></b><i>]]</i> [<b>--mirror-count</b>|<b>-N</b>[[<b>=</b>]<b><i>MIRROR_COUNT</i></b><i>]]</i> [<b>--no-verify</b>] [<b>--non-direct</b>|<b>-D</b>] [<b>--stats</b>|<b>--stats-interval</b>=<b><i>SECONDS</i></b><i>]</i> [<i>SETSTRIPE_OPTIONS</i> | <b>-f</b> <i>VICTIM_FILE</i>] <i>FILES_FROM</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command adds mirror(s) to existing file(s) specified by <i>FILES_FROM</i>.</p>
<p>The file(s) to be extended can already be a mirrored file, or just a regular non-mirrored file. If it's a non-mirrored file, then the command will convert it to a mirrored file.</p>
<p><i>FILES_FROM</i> may be:</p>
<dl> 
<dt><i>FILENAME</i> [<i>FILENAME</i> ...]</dt> 
<dd>File names are listed on command line. Multiple file names are separated by space char.</dd> 
<dt><b>-0</b>, <b>--null</b></dt> 
<dd>Read file names from stdin by default. Each file name is followed by a NUL char. Usually is used after a pipeline from <b>lfs find --print0</b> command.</dd> 
<dt><b>--files-from</b>=<b><i>LIST_FILE</i></b></dt> 
<dd>Read file names from file <i>LIST_FILE</i>. One line for each file name. If <i>LIST_FILE</i> is '<b>-</b>', read from stdin. If <b>--null</b> is specified at the same time, file names are separated by a NUL char.</dd> 
<dt><i>SETSTRIPE_OPTIONS</i></dt> 
<dd>specify the specific layout for the mirror. These are the same options that are used by <b>lfs-setstripe</b>(1). If <i>SETSTRIPE_OPTIONS</i> are not specified, then the stripe options inherited from the previous component will be used. If <i>VICTIM_FILE</i> is specified and exists, then the command will merge the layout from that file as a mirror added to the mirrored file. After the command is finished, the victim file will be removed.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--chunk-size</b>=<b><i>SIZE_MB</i></b></dt> 
<dd>The buffer chunk size in MB used to transfer data. It is 1 (MB) by default. But if <b>--aio-tasks</b>=0, the default value is 64 (MB).</dd> 
<dt><b>-F</b>, <b>--fid</b></dt> 
<dd>FID(s) are provided from command line/stdin/<i>LIST_FILE</i> instead of file path(s). Option <b>--lustre-dir</b>=<i>LUSTRE_MOUNT_POINT</i> must be specified at the same time.</dd> 
<dt><b>-f</b>, <b>--file</b> <b><i>VICTIM_FILE</i></b></dt> 
<dd>First, the contents of <i>VICTIM_FILE</i> will be verified to be the same as <i>FILENAME</i>. If they are, the layout of <i>VICTIM_FILE</i> will be merged as a mirror added to the mirrored file. Otherwise the layout of <i>VICTIM_FILE</i> will be unchanged. However, <b>--no-verify</b> can be specified to override this check. Once the command is complete <i>VICTIM_FILE</i> will be removed. This option cannot be specified with <i>SETSTRIPE_OPTIONS</i>.</dd> 
<dt><b>-N</b>, <b>--mirror-count</b>[[<b>=</b>]<b><i>MIRROR_COUNT</i></b><i>]</i></dt> 
<dd>Specifies that the next <i>MIRROR_COUNT</i> mirrors will have the following layout. This option can be repeated multiple times to separate mirrors that have different layouts. The <i>MIRROR_COUNT</i> argument is optional and will default to 1 if not specified. This lets a single mirror be specified easily with <b>-N</b>. The <b>--mirror-count</b>|<b>-N</b> option itself is also optional, and if not specified only 1 mirror will be created. The <i>MIRROR_COUNT</i> can be specified with a preceding '=' to indicate the number of <b>total</b> mirrors desired for the layout, such as <b>--mirror-count==</b><i>TOTAL_MIRROR_COUNT</i> or <b>-N=</b><i>TOTAL_MIRROR_COUNT</i>. This will create mirrors until the total number of mirrors in the layout is at least <i>TOTAL_MIRROR_COUNT</i>. This also means that if there are already at least <i>TOTAL_MIRROR_COUNT</i> mirrors in the layout then no new mirrors will be created.</dd> 
<dt><b>--no-verify</b></dt> 
<dd>This option indicates not to verify the mirror(s) from victim file(s) in case the victim file(s) contains the same data as the original mirrored file. This option can save siginificant time on file comparison if the file size is large, but it should only be used when the file contents are known to be the same.</dd> 
<dt><b>--non-direct</b>,<b>-D</b></dt> 
<dd>Use buffered, not <b>O_DIRECT</b>, read and write operations when migrating a file. This adds CPU and memory overhead for the data copy between kernel and userspace buffers, but avoids synchronous read and write operations that may slow down small file operations. <br/> This option cannot be used on encrypted files when the encryption key is not available. It will result in <b>-ENOKEY</b> being returned.</dd> 
<dt><b>--stats</b></dt> 
<dd>This option enables progress updates every 5 seconds, in YAML format.</dd> 
<dt><b>--stats-interval</b>=<i>STATS_INTERVAL</i></dt> 
<dd>This option enables progress updates every <i>STATS_INTERVAL</i> seconds, in YAML format.</dd> 
<dt><b>-W</b>, <b>--bandwidth</b> <b><i>BANDWIDTH_MB</i></b><i>[</i><b><i>MG</i></b><i>]</i></dt> 
<dd>Limit the read and write bandwidth a mirror extend consumes to no more than <i>BANDWIDTH_MB</i> MiB/s. An optional suffix can be used to specify units in <b>M</b>ebibytes or <b>G</b>ibibytes per second.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Add 2 mirrors to /mnt/lustre/file1. If file1 is a non-mirrored file, then the command will convert it to a mirrored file first and then add mirrors. Each mirror has the same default striping pattern with <i>STRIPE_COUNT</i> and <i>STRIPE_SIZE</i> inherited from filesystem-wide default values, and OST <i>POOL_NAME</i> inherited from parent directory:</p> <pre><b># lfs mirror extend -N2 /mnt/lustre/file1</b>
</pre> <p>Add 3 PFL mirrors to /mnt/lustre/file1. Each mirror has the same specified PFL layout:</p> <pre><b># lfs mirror extend -N3 -E 1M -c 1 -E 32M -c 4 -S 16M -E eof -c -1 /mnt/lustre/file1</b>
</pre> <p>Add 3 plain layout mirrors to /mnt/lustre/file1. The first mirror has a single stripe and 4MB stripe size. The second mirror has two stripes and locates on OSTs with indices 2 and 3 allocated from the <b>flash</b> OST pool. It also has 4MB stripe size inherited from the first mirror. The third mirror has two stripes and 4MB stripe size inherited from the previous mirror, and also has inherited OST <i>POOL_NAME</i> from parent directory:</p> <pre><b># lfs mirror extend -N -c 1 -S 4M -N -c 2 -o 2,3 -p flash -N -p none /mnt/lustre/file1</b>
</pre> <p>Add 5 PFL mirrors to /mnt/lustre/file1. The first and second mirrors have the same PFL layout. All of the components are allocated from the flash OST pool. The last three mirrors have the same PFL layout. All of these components have a stripe size of 16MB and use OSTs in the archive pool:</p> <pre><b># lfs mirror extend -N2 -E 4M -c 2 --pool flash -E eof -c 4 -N3 -E 16M -c 4 -S 16M --pool archive -E eof -c -1 /mnt/lustre/file1</b>
</pre> <p>Merge the layouts from /mnt/lustre/file2 and /mnt/lustre/file3, which contain the same data as /mnt/lustre/file1, use the layouts as mirrors and add them to /mnt/lustre/file1 without verification:</p> <pre><b># lfs mirror extend --no-verify -N -f /mnt/lustre/file2 -N -f /mnt/lustre/file3 /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror extend</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.11.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-delete</b>(1), <b>lfs-mirror-resync</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-setstripe</b>(1)</p>
