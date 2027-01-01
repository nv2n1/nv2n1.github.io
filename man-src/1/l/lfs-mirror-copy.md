---
title: "lfs-mirror-copy(1)"
name: "lfs-mirror-copy"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-copy/"
description: "lfs-mirror-copy – copy a mirror's content to other mirror(s) of a mirrored file"
---

<p>lfs-mirror-copy – copy a mirror's content to other mirror(s) of a mirrored file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror copy</code></td> <td><b>--read-mirror</b>|<b>-i</b> <i>SRC_ID0</i> <b>--write-mirror</b>|<b>-o</b> <i>TGT_ID1</i>[,<i>TGT_ID2</i>,...] <i>MIRRORED_FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command copies a mirror's content to other mirror(s) of a mirrored file, the file is specified by the path name <i>MIRRORED_FILE</i>, the mirrors are specified by their mirror ID.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--read-mirror</b><i>SRC_ID0</i></dt> 
<dd>This option indicates the content of which mirror specified by <i>SRC_ID0</i> needs to be read. The <i>SRC_ID0</i> is the numerical unique identifier for a mirror.</dd> 
<dt><b>-o</b>, <b>--write-mirror</b><i>TGT_ID1</i>[,<i>TGT_ID2</i>,...]</dt> 
<dd>This option indicates the content of which mirror(s) specified by mirror IDs needs to be written. The mirror IDs are separated with comma. If the mirror id <b>-1</b> is used here, it means that all mirrors other than the read mirror are to be written.</dd>
</dl> <h2>NOTES</h2>
<p>Be ware that the written mirror(s) will be marked as non-stale mirror(s), be careful that after using this command, you could get a file with non-stale mirrors while containing different contents.</p> <h2>EXAMPLES</h2>
<p>Copy the content of mirror with mirror ID 1 to the mirrors with mirror ID 2 and mirror ID 3 in /mnt/lustre/file1:</p> <pre><b># lfs mirror copy -i1 -o2,3 /mnt/lustre/file1</b>
</pre> <p>Copy the content of mirror with mirror ID 1 to all other mirrors in /mnt/lustre/file1:</p> <pre><b># lfs mirror copy -i1 -o-1 /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror copy</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-getstripe</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-read</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-mirror-write</b>(1), <b>lfs-setstripe</b>(1)</p>
