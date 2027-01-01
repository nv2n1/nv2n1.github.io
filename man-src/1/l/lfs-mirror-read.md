---
title: "lfs-mirror-read(1)"
name: "lfs-mirror-read"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-read/"
description: "lfs-mirror-read – read a mirror's content of a mirrored file"
---

<p>lfs-mirror-read – read a mirror's content of a mirrored file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror read</code></td> <td><b>--mirror-id</b>|<b>-N</b> <i>MIRROR_ID</i> [<b>--outfile</b>|<b>-o</b> <i>OUTPUT_FILE</i>] <i>MIRRORED_FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command reads the content of a file's mirror, the file is specified by the path name <i>MIRRORED_FILE</i>, the mirror is specified by its mirror ID <i>MIRROR_ID</i>.</p>
<p>If an <i>OUTPUT_FILE</i> is specified, the content will be written to the file, otherwise the standard output stream will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-N</b>, <b>--mirror-id</b> <i>MIRROR_ID</i></dt> 
<dd>This option indicates the content of which mirror specified by <i>MIRROR_ID</i> needs to be read. The <i>MIRROR_ID</i> is the numerical unique identifier for a mirror.</dd> 
<dt><b>-o</b>, <b>--outfile</b> <i>output_file</i></dt> 
<dd>The path name of the output file, if not specified, the standard output stream will be used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Dump the content of mirror with mirror ID 3 for /mnt/lustre/file1 to STDOUT:</p> <pre><b># lfs mirror read --mirror-id 3 /mnt/lustre/file1</b>
</pre> <p>Dump the content of mirror with mirror ID 2 for /mnt/lustre/file1 to file /tmp/m2:</p> <pre><b># lfs mirror read -N 2 -o /tmp/m2 /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror read</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.12.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-getstripe</b>(1), <b>lfs-mirror-copy</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-delete</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-resync</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-mirror-write</b>(1), <b>lfs-setstripe</b>(1)</p>
