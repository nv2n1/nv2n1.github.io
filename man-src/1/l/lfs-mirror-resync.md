---
title: "lfs-mirror-resync(1)"
name: "lfs-mirror-resync"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-resync/"
description: "lfs-mirror-resync – resynchronize an out-of-sync mirrored file"
---

<p>lfs-mirror-resync – resynchronize an out-of-sync mirrored file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror resync</code></td> <td>[<b>--only</b> <i>MIRROR_ID</i>[,...]] [<b>--bandwidth=</b>|<b>-W</b> <i>BANDWIDTH_MB</i>] [<b>--force-resync</b>|<b>-f</b>] [<b>--stats</b>] [<b>--stats-interval=</b><i>INTERVAL_SECONDS</i>] <i>MIRRORED_FILE</i> [<i>MIRRORED_FILE2</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command resynchronizes out-of-sync mirrored file(s) specified by the path name <i>MIRRORED_FILE</i>.</p>
<p>If there is no stale mirror for the <i>MIRRORED_FILE</i>(s), then the command does nothing. If mirrors are inconsistent but no components are marked as stale, the command will fail with an error message suggesting the use of <b>--force-resync</b>. Otherwise, it will copy data from synced mirror to stale mirror(s), and mark all successfully copied mirror(s) as SYNC.</p>
<p>If <b>--only</b> option is not specified, the <b>nosync</b> mirror(s) (i.e. components that have this flag set) will not be synced.</p>
<p>If <b>--only</b> <i>MIRROR_ID</i>[,...] option is specified, then the command will resynchronize the mirror(s) specified by the IR MIRROR_ID (s), even nosync mirror(s) will be resynchronized as well. This option cannot be used when multiple mirrored files are specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--only <i>MIRROR_ID</i></b><i>[</i><b><i>,</i></b><i>...]</i></dt> 
<dd>This option indicates which mirror(s) specified by <i>MIRROR_ID</i>(s) needs to be resynchronized. The <i>MIRROR_ID</i> is the numerical unique identifier for a mirror. Multiple <i>MIRROR_ID</i>s are separated by comma. This option cannot be used when multiple mirrored files are specified.</dd> 
<dt><b>-f</b>, <b>--force-resync</b></dt> 
<dd>Force resynchronization of specified mirrors even when they are not marked as stale. This option requires the <b>--only</b> option to specify which mirrors to resync. When mirrors are inconsistent but no components are marked as stale, normal resync will fail with an error message suggesting the use of this option.</dd> 
<dt><b>--stats</b></dt> 
<dd>This option enables progress updates every 5 seconds, in YAML format.</dd> 
<dt><b>--stats-interval=</b><i>STATS_INTERVAL</i></dt> 
<dd>This option enables progress updates every <i>STATS_INTERVAL</i> seconds, in YAML format.</dd> 
<dt><b>-W</b>, <b>--bandwidth</b> <i>BANDWIDTH_MB</i>[<b>MG</b>]</dt> 
<dd>Limit the read and write bandwidth a mirror resync consumes to no more than <i>BANDWIDTH_MB</i> MiB/s. An optional suffix can be used to specify units in <b>M</b>egabytes or <b>G</b>igabytes per second.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Resynchronize all of the stale and sync-able mirror(s) for /mnt/lustre/file1 and /mnt/lustre/file2:</p> <pre><b># lfs mirror resync /mnt/lustre/file1 /mnt/lustre/file2</b>
</pre> <p>Resynchronize mirrors with mirror ID 4 and 5 for /mnt/lustre/file1 even if they are not marked as STALE:</p> <pre><b># lfs mirror resync --only 4,5 /mnt/lustre/file1</b>
</pre> <p>Force resynchronization of mirror 2 when mirrors are inconsistent but not marked as stale:</p> <pre><b># lfs mirror resync --only 2 --force-resync /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror resync</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.11.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-setstripe</b>(1)</p>
