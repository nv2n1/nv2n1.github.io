---
title: "lctl-snapshot-modify(8)"
name: "lctl-snapshot-modify"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-snapshot-modify/"
description: "lctl-snapshot_modify – modify Lustre snapshot"
---

<p>lctl-snapshot_modify – modify Lustre snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl snapshot_modify</code></td> <td>[<b>-c</b>|<b>--comment</b> <i>COMMENT</i>] {<b>-F</b>|<b>--fsname</b> <i>FSNAME</i>} [<b>-h</b>|<b>--help</b>] {<b>-n</b>|<b>--name</b> <i>SSNAME</i>} [<b>-N</b>|<b>--new</b> <i>NEW_SSNAME</i>] [<b>-r</b>|<b>--rsh</b> <i>REMOTE_SHELL</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Modify the specified snapshot. The tool loads system configuration from the file <b>/etc/ldev.conf</b> as described in the <b>lctl</b>(8) <b>SNAPSHOT</b> section. Then, the snapshot pieces are modified on every Lustre target (MGT/MDT/OST).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--comment</b> <i>COMMENT</i></dt> 
<dd>Add comment (if it had not been specified with <b>snapshot_create</b>) or change the comment for the given snapshot.</dd> 
<dt><b>-F</b>, <b>--fsname</b> <i>FSNAME</i></dt> 
<dd>The filesystem name.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>For help information.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>SSNAME</i></dt> 
<dd>The snapshot (to be modified) name must be specified.</dd> 
<dt><b>-N</b>, <b>--new</b> <i>NEW_SSNAME</i></dt> 
<dd>Rename the snapshot to the new name. It follows the general ZFS snapshot name rules, such as the max length is 256 bytes, cannot conflict with the reserved names, and so on.</dd> 
<dt><b>-r</b>, <b>--rsh</b> <i>REMOTE_SHELL</i></dt> 
<dd>Specify a shell to communicate with remote targets. The default value is <b>ssh</b>. It is the system admin's duty to guarantee that the specified <i>REMOTE_SHELL</i> works well among targets without password authentication.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-snapshot-modify</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-barrier</b>(8), <b>lctl-lcfg</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8), <b>lctl-snapshot-list</b>(8), <b>lctl-snapshot-mount</b>(8), <b>lctl-snapshot-umount</b>(8)</p>
