---
title: "lfs-fid2path(1)"
name: "lfs-fid2path"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-fid2path/"
description: "lfs-fid2path – print the pathname(s) for a file identifier"
---

<p>lfs-fid2path – print the pathname(s) for a file identifier</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs fid2path</code></td> <td>[<i>OPTION</i>]... <i>FSNAME</i>|<i>MOUNT_POINT</i> <i>FID</i>...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs fid2path</b> maps a numeric Lustre File IDentifier (FID) to one or more pathnames that have hard links to that file. This allows resolving filenames for FIDs used in console error messages, and resolving all of the pathnames for a file that has multiple hard links. Pathnames are resolved relative to the <i>MOUNT_POINT</i> specified, or relative to the filesystem mount point if <i>FSNAME</i> is provided.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-0</b>, <b>--print0</b></dt> 
<dd>Print the full pathname, followed by a NUL character instead of the newline character.</dd> 
<dt><b>-f</b>, <b>--print-fid</b></dt> 
<dd>Print the FID with the path.</dd> 
<dt><b>-c</b>, <b>--print-link</b></dt> 
<dd>Print the current link number with each pathname or parent directory.</dd> 
<dt><b>-l</b>, <b>--link=<i>LINK_NUM</i></b></dt> 
<dd>If a file has multiple hard links, then print only the specified <i>LINK_NUM</i>, starting at link 0. If multiple FIDs are given, but only one pathname is needed for each file, use <b>--link=0</b>.</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>Print only the filename instead of whole pathname</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lfs fid2path /mnt/testfs [0x200000403:0x11f:0x0]</b>
/mnt/testfs/etc/hosts
<b># lfs fid2path -0 /mnt/lustre 0x200000401:0x6:0x0 | xargs --null</b>
/mnt/lustre/Test_
file /mnt/lustre/Link_
file
<b># lfs fid2path -n /mnt/testfs [0x200000403:0x11f:0x0]</b>
hosts
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs fid2path</b> is part of the <b>lustre</b>(7) filesystem package since release 2.0.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-getstripe</b>(1), <b>lfs-path2fid</b>(1), <b>llapi_fid2path</b>(3), <b>lustre</b>(7)</p>
