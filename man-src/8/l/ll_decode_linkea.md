---
title: "ll_decode_linkea(8)"
name: "ll_decode_linkea"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ll_decode_linkea/"
description: "ll_decode_linkea – display parent FIDs and name of a Lustre file"
---

<p>ll_decode_linkea – display parent FIDs and name of a Lustre file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ll_decode_linkea</code></td> <td><i>FILE</i> [<i>FILE</i>...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>ll_decode_linkea</b> decodes and prints the Lustre parent FIDs and name of a Lustre file, which are stored in the &quot;trusted.link&quot; attribute on MDT. This is accessible to <b>ll_decode_linkea</b> not only through Lustre client, but also when the MDT filesystem is mounted locally as type ldiskfs for maintenance.</p>
<p>The &quot;trusted.link&quot; extended attribute is saved when file/directory is created, and modified when renaming or hard link happens.</p>
<p>The parent FID is useful in case of MDT corruption. The fsck of ldiskfs can recover most of the ldiskfs hierarchy, but it might leave some files or directories under lost+found. The parent FIDs can be used to determine the right Lustre paths to move them to.</p> <h2>EXAMPLES</h2>
<pre><b>root@mdt1# cd /mnt/mdt/lost+found</b>
<b>root@mdt1# ll_decode_linkea #123451 #123452</b>
#123451: count 2
    0: [0x200034021:0x2:0x0], name &quot;file1&quot;
    1: [0x200034021:0x1:0x0], name &quot;file1_link&quot;
#123452: count 1
    0: [0x200000007:0x1:0x0], name &quot;file2&quot;
</pre>
<p>This shows that there are 2 files in lost+found. <b>ll_decode_linkea</b> prints all of the parent FIDs of these files. file1 has two hard links, that is why it has two parent directories. <b>lfs fid2path</b> could be used to extract the paths of the parents.</p>
<p>Since &quot;trusted.link&quot; xattr is accessible on Lustre client too, <b>ll_decode_linkea</b> could also be used on Lustre client.</p> <h2>AVAILABILITY</h2>
<p><b>ll_decode_linkea</b> is part of the <b>lustre</b>(7) filesystem package since release 2.9.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustre</b>(7)</p>
