---
title: "lctl-snapshot-destroy(8)"
name: "lctl-snapshot-destroy"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-snapshot-destroy/"
description: "lctl-snapshot_destroy – destroy Lustre snapshot"
---

<p>lctl-snapshot_destroy – destroy Lustre snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl snapshot_destroy</code></td> <td>[<b>-f</b>|<b>--force</b>] {<b>-F</b>|<b>--fsname</b> <i>FSNAME</i>} [<b>-h</b>|<b>--help</b>] {<b>-n</b>|<b>--name</b> <i>SSNAME</i>} [<b>-r</b>|<b>--rsh</b> <i>REMOTE_SHELL</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Destroy the specified snapshot. The tool loads system configuration from the file <b>/etc/ldev.conf</b> as described in the <b>lctl</b>(8) <b>SNAPSHOT</b> section. Then, the snapshot pieces are destroyed on every Lustre target (MGT/MDT/OST).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Destroy the specified snapshot by force. If the snapshot is mounted (see <b>snapshot_mount</b>), it will be unmounted first and then destroyed. Even if some pieces of the snapshot are lost or broken for some reason(s), the remaining parts of the snapshot can still be destroyed with this option specified.</dd> 
<dt><b>-F</b>, <b>--fsname</b> <i>FSNAME</i></dt> 
<dd>The filesystem name.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>For help information.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>SSNAME</i></dt> 
<dd>The snapshot (to be destroyed) name must be specified.</dd> 
<dt><b>-r</b>, <b>--rsh</b> <i>REMOTE_SHELL</i></dt> 
<dd>Specify a shell to communicate with remote targets. The default value is <b>ssh</b>. It is the system admin's duty to guarantee that the specified <i>REMOTE_SHELL</i> works well among targets without password authentication.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-snapshot-destroy</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-barrier</b>(8), <b>lctl-lcfg</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-list</b>(8), <b>lctl-snapshot-modify</b>(8), <b>lctl-snapshot-mount</b>(8), <b>lctl-snapshot-umount</b>(8)</p>
