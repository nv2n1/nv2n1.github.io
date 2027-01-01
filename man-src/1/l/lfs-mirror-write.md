---
title: "lfs-mirror-write(1)"
name: "lfs-mirror-write"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-write/"
description: "lfs-mirror-write – write a mirror's content of a mirrored file"
---

<p>lfs-mirror-write – write a mirror's content of a mirrored file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror write</code></td> <td><b>--mirror-id</b>|<b>-N</b> <i>MIRROR_ID</i> [<b>--inputfile</b>|<b>-i</b> <i>INPUT_FILE</i>] <i>MIRRORED_FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command writes the content of a file's mirror, the file is specified by the path name <i>MIRRORED_FILE</i>, the mirror is specified by its mirror ID <i>MIRROR_ID</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-N</b>, <b>--mirror-id</b> <i>MIRROR_ID</i></dt> 
<dd>This option indicates the content of which mirror specified by <i>MIRROR_ID</i> needs to be written. The <i>MIRROR_ID</i> is the numerical unique identifier for a mirror.</dd> 
<dt><b>-i</b>, <b>--inputfile</b> <i>INPUT_FILE</i></dt> 
<dd>The path name of the input file, if not specified, the standard input stream will be used. The input stream or input_file cannot be the same mirrored file as the <i>MIRRORED_FILE</i>. if you'd like to copy a mirror's content to another mirror of the same mirrored file, use <b>lfs mirror copy</b> command.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Write the content of /tmp/src_file to the mirror with ID 3 for /mnt/lustre/file1:</p> <pre><b># lfs mirror write --mirror-id 3 /mnt/lustre/file1 &lt; /tmp/src_file</b>
</pre> <p>Write the content of /tmp/src_file to the mirror with mirror ID 2 for /mnt/lustre/file1:</p> <pre><b># lfs mirror write -N2 -i /tmp/src_file /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror write</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.12.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-getstripe</b>(1), <b>lfs-mirror-copy</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-read</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-setstripe</b>(1)</p>
