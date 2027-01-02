---
title: "lctl-snapshot-list(8)"
name: "lctl-snapshot-list"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-snapshot-list/"
description: "lctl-snapshot_list – query Lustre snapshot"
---

<p>lctl-snapshot_list – query Lustre snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl snapshot_list</code></td> <td>[<b>-d</b>|<b>--detail</b>] {<b>-F</b>|<b>--fsname</b> <i>FSNAME</i>} [<b>-h</b>|<b>--help</b>] [<b>-n</b>|<b>--name</b> <i>SSNAME</i>] [<b>-r</b>|<b>--rsh</b> <i>REMOTE_SHELL]</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Query the snapshot information, such as fsname of the snapshot, comment, create time, the latest modification time, including mount status and other details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--detail</b></dt> 
<dd>List all the information available for each piece of the snapshot on every target (MGT/MDT/OST). Usually, the information for each piece of the snapshot are the same unless some error occurred during the snapshot operations, such as partly modified or mount. This option allows to check related issues.</dd> 
<dt><b>-F</b>, <b>--fsname</b> <i>FSNAME</i></dt> 
<dd>The filesystem name.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>For help information.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>SSNAME</i></dt> 
<dd>The snapshot's name to be queried. If no snapshot name is specified, then all the snapshots belonging to current Lustre filesystem will be listed.</dd> 
<dt><b>-r</b>, <b>--rsh</b> <i>REMOTE_SHELL</i></dt> 
<dd>Specify a shell to communicate with remote targets. The default value is <b>ssh</b>. It is the system admin's duty to guarantee that the specified <i>REMOTE_SHELL</i> works well among targets without password authentication.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-snapshot-list</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-barrier</b>(8), <b>lctl-lcfg</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8), <b>lctl-snapshot-modify</b>(8), <b>lctl-snapshot-mount</b>(8), <b>lctl-snapshot-umount</b>(8)</p>
