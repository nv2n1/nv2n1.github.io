---
title: "lctl-snapshot-umount(8)"
name: "lctl-snapshot-umount"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-snapshot-umount/"
description: "lctl-snapshot_umount – unmount Lustre snapshot"
---

<p>lctl-snapshot_umount – unmount Lustre snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl snapshot_umount</code></td> <td>{<b>-F</b>|<b>--fsname</b> <i>FSNAME</i>} [<b>-h</b>|<b>--help</b>] {<b>-n</b>|<b>--name</b> <i>SSNAME</i>} [<b>-r</b>|<b>--rsh</b> <i>REMOTE_SHELL</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Unmount the specified snapshot on the servers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--fsname</b> <i>fsname</i></dt> 
<dd>The filesystem name.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>For help information.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>ssname</i></dt> 
<dd>The snapshot (to be unmounted) name must be specified.</dd> 
<dt><b>-r</b>, <b>--rsh</b> <i>remote_shell</i></dt> 
<dd>Specify a shell to communicate with remote targets. The default value is <b>ssh</b>. It is the system admin's duty to guarantee that the specified <i>remote_shell</i> works well among targets without password authentication.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-snapshot-umount</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-barrier</b>(8), <b>lctl-lcfg</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8), <b>lctl-snapshot-list</b>(8), <b>lctl-snapshot-modify</b>(8), <b>lctl-snapshot-mount</b>(8)</p>
