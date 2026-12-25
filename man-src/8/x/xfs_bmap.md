---
title: "xfs_bmap(8)"
name: "xfs_bmap"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_bmap/"
description: "xfs_bmap – print block mapping for an XFS file"
---

<p>xfs_bmap – print block mapping for an XFS file</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_bmap [ -adelpv ] [ -n num_extents
    ] file
  
  xfs_bmap -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_bmap</b> prints the map of disk blocks used by files in an XFS filesystem. The map lists each <i>extent</i> used by the file, as well as regions in the file that do not have any corresponding blocks (holes). Each line of the listings takes the following form:</p>

<p><i>extent</i>: [<i>startoffset</i>..<i>endoffset</i>]: <i>startblock</i>..<i>endblock</i></p>
<p>Holes are marked by replacing the <i>startblock</i>..<i>endblock</i> with <i>hole</i>. All the file offsets and disk blocks are in units of 512-byte blocks, no matter what the filesystem's block size is.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>If this option is specified, information about the file's attribute fork is printed instead of the default data fork.</dd> 
<dt><b>-e</b></dt> 
<dd>If this option is used, <b>xfs_bmap</b> obtains all delayed allocation extents, and does not flush dirty pages to disk before querying extent data. With the <b>-v</b> option, the <i>flags</i> column will show which extents have not yet been allocated.</dd> 
<dt><b>-l</b></dt> 
<dd>If this option is used, then</dd>
</dl>
<p>&lt;<i>nblocks</i>&gt; blocks</p>
<dl> 
 
<dd>will be appended to each line. <i>nblocks</i> is the length of the extent described on the line in units of 512-byte blocks.</dd> 
 
<dd>This flag has no effect if the <b>-v</b> option is used.</dd>
</dl>
<dl> 
<dt><b>-n</b><i> num_extents</i></dt> 
<dd>If this option is given, <b>xfs_bmap</b> will display at most <i>num_extents</i> extents. In the absence of <b>-n</b>, <b>xfs_bmap</b> will display all extents in the file.</dd> 
<dt><b>-p</b></dt> 
<dd>If this option is used, <b>xfs_bmap</b> obtains all unwritten (preallocated) extents that do not contain written data. With the <b>-v</b> option, the <i>flags</i> column will show which extents are preallocated/unwritten.</dd> 
<dt><b>-v</b></dt> 
<dd>Shows verbose information. When this flag is specified, additional AG specific information is appended to each line in the following form:</dd>
</dl>
<p><i>agno</i> (<i>startagoffset</i>..<i>endagoffset</i>) <i>nblocks</i> <i>flags</i></p>
<dl> 
 
<dd>A second <b>-v</b> option will print out the <i>flags</i> legend.</dd>
</dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xfs_fsr/">xfs_fsr</a></b>(8), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5).</p>
