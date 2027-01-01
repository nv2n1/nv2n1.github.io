---
title: "lfs-path2fid(1)"
name: "lfs-path2fid"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-path2fid/"
description: "lfs-path2fid – print the file identifier for a given pathname"
---

<p>lfs-path2fid – print the file identifier for a given pathname</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs path2fid</code></td> <td><i>DIRECTORY</i>|<i>FILE</i>...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs path2fid</b> prints the File Identifier for the specified <i>FILE</i> or <i>DIRECTORY</i>. The FID is unique for each file in the filesystem, and is never reused for other files if the file is deleted.</p>
<p>The FID is also available for regular files via <b>lfs getstripe -F</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--parents</b></dt> 
<dd>Print out the parent FID and name(s) of the given entries. If an entry has multiple links, these are displayed on a single line, tab-separated.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>$ lfs path2fid /mnt/lustre/etc/hosts</b>
[0x200000403:0x11f:0x0]
<b>$ lfs path2fid --parents /mnt/lustre/etc/hosts</b>
[0x200000403:0x101:0x0]/hosts
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs path2fid</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-fid2path</b>(1), <b>lfs-getstripe</b>(1), <b>llapi_path2fid</b>(3), <b>llapi_path2parent</b>(3), <b>lustre</b>(7)</p>
