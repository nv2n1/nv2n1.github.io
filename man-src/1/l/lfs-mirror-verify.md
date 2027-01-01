---
title: "lfs-mirror-verify(1)"
name: "lfs-mirror-verify"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-verify/"
description: "lfs-mirror-verify – verify mirrored file(s)"
---

<p>lfs-mirror-verify – verify mirrored file(s)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror verify</code></td> <td>[<b>--only</b> <i>MIRROR_ID</i>[,<i>MIRROR_ID2</i>,...]] [<b>--stale</b>|<b>-s</b>] [<b>--verbose</b>|<b>-v</b>] <i>MIRRORED_FILE</i> [<i>MIRRORED_FILE2</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command verifies that each SYNC mirror of a mirrored file specified by the path name <i>MIRRORED_FILE</i> contains exactly the same data. It supports specifying multiple mirrored files in one command line.</p>
<p>This is a scrub tool that should be run in regular basis to make sure that mirrored files are not corrupted. The command won't repair the file if it turns out to be corrupted. Usually administrator should check the file content from each mirror and decide which one is correct and then invoke <b>lfs mirror resync</b> to repair it manually.</p>
<p>If <b>--only</b> <i>MIRROR_ID</i>[,<i>MIRROR_ID2</i>,...] option is specified, then the command will only verify the mirrors specified by <i>MIRROR_ID</i>s contain exactly the same data. At least two <i>MIRROR_ID</i>s are required. This option cannot be used when multiple mirrored files are specified.</p>
<p>If <b>--verbose</b>|<b>-v</b> option is specified, then the command will print where the differences are if the data do not match. Otherwise, the command will just return an error in that case. This option can be repeated for multiple times to print more information.</p>
<p>if <b>--stale</b>|<b>-s</b> option is specified, then the command will check the mirrors of file and mark them stale based on the data consistency and intelligent heuristics.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--only</b> <i>MIRROR_ID</i><b><i>[,</i><i>MIRROR_ID2</i></b><i>,...]</i></dt> 
<dd>This option indicates which mirrors specified by <i>MIRROR_ID</i>s need to be verified. The <i>MIRROR_ID</i> is the numerical unique identifier for a mirror. Multiple <i>MIRROR_ID</i>s are separated by comma.</dd> 
<dt><b>-s</b>, <b>--stale</b></dt> 
<dd>This option indicates the command will check the mirrors of file and mark them stale based on the data consistency and intelligent heuristics.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>This option indicates the command will print where the differences are if the data do not match.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Verify that each mirror of /mnt/lustre/file1 contains exactly the same data:</p> <pre><b># lfs mirror verify /mnt/lustre/file1</b>
</pre> <p>Separately verify that each mirror of /mnt/lustre/file1 and /mnt/lustre/file2 contain exactly the same data. Print where the differences are if the data do not match:</p> <pre><b># lfs mirror verify -v /mnt/lustre/file1 /mnt/lustre/file2</b>
</pre> <p>Verify mirrors with mirror ID 4 and 5 of /mnt/lustre/file1 contain exactly the same data:</p> <pre><b># lfs mirror verify --only 4,5 /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror verify</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.11.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-resync</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-setstripe</b>(1)</p>
