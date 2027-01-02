---
title: "lctl-snapshot-mount(8)"
name: "lctl-snapshot-mount"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-snapshot-mount/"
description: "lctl-snapshot_mount – mount Lustre snapshot"
---

<p>lctl-snapshot_mount – mount Lustre snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl snapshot_mount</code></td> <td>{<b>-F</b>|<b>--fsname</b> <i>FSNAME</i>} [<b>-h</b>|<b>--help</b>] {<b>-n</b>|<b>--name</b> <i>SSNAME}</i> [<b>-r</b>|<b>--rsh</b> <i>REMOTE_SHELL</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Mount the specified snapshot on the servers. As a read-only filesystem, mounted snapshots cannot be renamed. It is the user's duty to mount client (must be mounted in read-only mode with &quot;-o ro&quot;) to the snapshot when needed. <b>NOTE:</b> the snapshot has its own fsname that is different from the original filesystem fsname, it can be queried via <b>snapshot_list</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--fsname</b> <i>FSNAME</i></dt> 
<dd>The filesystem name.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>For help information.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>SSNAME</i></dt> 
<dd>The snapshot (to be mounted) name must be specified.</dd> 
<dt><b>-r</b>, <b>--rsh</b> <i>REMOTE_SHELL</i></dt> 
<dd>Specify a shell to communicate with remote targets. The default value is <b>ssh</b>. It is the system admin's duty to guarantee that the specified <i>REMOTE_SHELL</i> works well among targets without password authentication.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-snapshot-mount</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-barrier</b>(8), <b>lctl-lcfg</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8), <b>lctl-snapshot-list</b>(8), <b>lctl-snapshot-modify</b>(8), <b>lctl-snapshot-umount</b>(8)</p>
