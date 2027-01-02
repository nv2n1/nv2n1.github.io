---
title: "mkfs.zonefs(8)"
name: "mkfs-zonefs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkfs-zonefs/"
description: "mkzonefs – Create a zonefs file system on a zoned block device"
---

<p>mkzonefs – Create a zonefs file system on a zoned block device</p>
 <h2>SYNOPSIS</h2>
<pre><code>mkzonefs [ -h|--help ] [ -v ] [ -f ] [ -L label ] [ -o features ] device</code></pre><h2>DESCRIPTION</h2>
<p><b>mkzonefs</b> is used to create a zonefs file system on a zoned block device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short usage message and return  </dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose output.  </dd> 
<dt><b>-f</b></dt> 
<dd>Overwrite existing file system format on the device.  </dd> 
<dt><b>-L</b><i> label</i></dt> 
<dd>Specify a label (volume name). A label must not exceed 32 characters.  </dd> 
<dt><b>-o</b><i> features</i></dt> 

</dl>
<p>Specify optional features. Features are comma separated and may take an argument using the equal (&quot;=&quot;) sign. The following features are supported.</p><dl> 
<dt><b>aggr_cnv</b></dt> 
<dd>Aggregate contiguous conventional zones into a single file. Default: disabled (create one file per zone).</dd> 
<dt><b>uid</b>=<i>UID</i></dt> 
<dd>Create files with <i>UID</i> as the owner user. The default is the &quot;root&quot; user (UID 0).</dd> 
<dt><b>gid</b>=<i>GID</i></dt> 
<dd>Create files with <i>GID</i> as the group owner. The default is the &quot;root&quot; group (GID 0).</dd> 
<dt><b>perm</b>=<i>permissions</i></dt> 
<dd>Create files with <i>permissions</i> as access rights. The default is &quot;640&quot;.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b>zonefs</b>(5)</p>
 <h2>AUTHOR</h2>
<p>This version of <b>mkzonefs</b> was written by Damien Le Moal.</p>
 <h2>AVAILABILITY</h2>
<p><b>mkzonefs</b> is available from https://github.com/westerndigitalcorporation/zonefs-tools/</p>
