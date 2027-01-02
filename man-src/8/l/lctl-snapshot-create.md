---
title: "lctl-snapshot-create(8)"
name: "lctl-snapshot-create"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-snapshot-create/"
description: "lctl-snapshot_create – create Lustre snapshot"
---

<p>lctl-snapshot_create – create Lustre snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl snapshot_create</code></td> <td>[<b>-b</b>|<b>--barrier</b> [<b>on</b>|<b>off</b>]] [<b>-c</b>|<b>--comment</b> <i>COMMENT</i>] {<b>-F</b>|<b>--fsname</b> <i>FSNAME</i>} [<b>-h</b>|<b>--help</b>] {<b>-n</b>|<b>--name</b> <i>SSNAME</i>} [<b>-r</b>|<b>--rsh</b> <i>REMOTE_SHELL</i>] [<b>-t</b>|<b>--timeout</b> <i>TIMEOUT</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Create snapshot with the given name. The tool loads system configuration from the file <b>/etc/ldev.conf</b> as described in the <b>lctl</b>(8) <b>SNAPSHOT</b> section. Then, the snapshot pieces are created on every Lustre target (MGT/MDT/OST).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--barrier</b> [<b>on</b>|<b>off</b>]</dt> 
<dd>Set write barrier on all MDTs before creating the snapshot. The default value is <b>on</b>. If you are confident about the system consistency, or not require the full consistency and want to avoid blocking applications when creating the snapshot, then you can specify barrier <b>off</b>. That will save time when creating the snapshot. If the barrier is <b>on</b>, then the timeout of the barrier can be specified via <b>-t</b> option as described in the subsequent section.</dd> 
<dt><b>-c</b>, <b>--comment</b> <i>COMMENT</i></dt> 
<dd>Add an optional comment to the <b>snapshot_create</b> request. The comment can include anything to describe what the snapshot is for or for a reminder. The comment can be shown via <b>snapshot_list</b>.</dd> 
<dt><b>-F</b>, <b>--fsname</b> <i>FSNAME</i></dt> 
<dd>The filesystem name.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>For help information.</dd> 
<dt><b>-n</b>, <b>--name</b> <i>SSNAME</i></dt> 
<dd>The snapshot's name must be specified. It follows the general ZFS snapshot name rules, such as the max length is 256 bytes, cannot conflict with the reserved names, and so on.</dd> 
<dt><b>-r</b>, <b>--rsh</b> <i>REMOTE_SHELL</i></dt> 
<dd>Specify a shell to communicate with remote targets. The default value is <b>ssh</b>. It is the system admin's duty to guarantee that the specified <i>REMOTE_SHELL</i> works well among targets without password authentication.</dd> 
<dt><b>-t</b>, <b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>If write barrier is <b>on</b>, then the <i>TIMEOUT</i> specifies the write barrier's lifetime in second. The default value is 30.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-snapshot-create</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-barrier</b>(8), <b>lctl-lcfg</b>(8), <b>lctl-snapshot-destroy</b>(8), <b>lctl-snapshot-list</b>(8), <b>lctl-snapshot-modify</b>(8), <b>lctl-snapshot-mount</b>(8), <b>lctl-snapshot-umount</b>(8)</p>
