---
title: "zfs-wait(8)"
name: "zfs-wait"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-wait/"
description: "zfs-wait – wait for activity in ZFS filesystem to stop"
---

<p><code>zfs-wait</code> – wait for activity in ZFS filesystem to stop</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>wait</code> [<code>-t</code> <var>activity</var>[,<var>activity</var>]…] <var>filesystem</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Waits until all background activity of the given types has ceased in the given filesystem. The activity could cease because it has completed or because the filesystem has been destroyed or unmounted. If no activities are specified, the command waits until background activity of every type listed below has ceased. If there is no activity of the given types in progress, the command returns immediately.</p>
<p>These are the possible values for <var>activity</var>, along with what each one waits for:</p> <dl> 
<dt><b>deleteq</b></dt> 
<dd>The filesystem's internal delete queue to empty</dd>
</dl> <p>Note that the internal delete queue does not finish draining until all large files have had time to be fully destroyed and all open file handles to unlinked files are closed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-lsof/">lsof</a>(8)</p>
