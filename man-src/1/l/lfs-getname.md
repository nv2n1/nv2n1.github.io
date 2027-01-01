---
title: "lfs-getname(1)"
name: "lfs-getname"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-getname/"
description: "lfs-getname – retrieve the filesystem name and instance ID"
---

<p>lfs-getname – retrieve the filesystem name and instance ID</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs getname</code></td> <td>[<b>--help</b>|<b>-h</b>] [<b>--instance</b>|<b>-i</b>] [<b>--fsname</b>|<b>-n</b>] [<b>--uuid</b>|<b>-u</b>] [<i>PATHNAME</i>...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Print the filesystem name, instance ID, and mountpoint for all Lustre mount points on the local client. If one or more <i>PATHNAME</i> arguments are provided, then only print the Lustre filesystem name and instance ID for these mount points.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-i</b>, <b>--instance</b></dt> 
<dd>Only show the mount instance ID for each filesystem. If <b>-i</b> is used with a single <i>PATHNAME</i> then the instance ID is printed without the mountpoint.</dd> 
<dt><b>-n</b>, <b>--fsname</b></dt> 
<dd>Print only the Lustre filesystem name for each filesystem. If <b>-n</b> is used with a single <i>PATHNAME</i> then the filesystem name is printed without the mountpoint.</dd> 
<dt><b>-u</b>, <b>--uuid</b></dt> 
<dd>Print only the UUID for this client filesystem mountpoint. Note that this is not a common UUID suitable for mounting the filesystem with, but rather a unique identifier for this specific mount instance. If <b>-u</b> is used with a single <i>PATHNAME</i> then the uuid is printed without the mountpoint.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lfs getname</b>
myth-ffff880428703400 /myth
testfs-ffff937009271000 /mnt/testfs</pre>
<pre><b># lfs getname -n /mnt/testfs</b>
testfs</pre>
<pre><b># lfs getname -i /mnt/testfs</b>
ffff937009271000</pre>
<pre><b># lfs getname -u /mnt/testfs</b>
78adbfe8-1c12-4bd2-a485-69afa166677e
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs getname</b> is part of the <b>lustre</b>(7) filesystem package since release 2.2.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>llapi_getname</b>(3), <b>lustre</b>(7)</p>
