---
title: "zpool-checkpoint(8)"
name: "zpool-checkpoint"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-checkpoint/"
description: "zpool-checkpoint – check-point current ZFS storage pool state"
---

<p><code>zpool-checkpoint</code> – check-point current ZFS storage pool state</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>checkpoint</code> [<code>-d</code> [<code>-w</code>]] <var>pool</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Checkpoints the current state of <var>pool</var> , which can be later restored by <code>zpool</code> <code>import --rewind-to-checkpoint</code>. The existence of a checkpoint in a pool prohibits the following <code>zpool</code> subcommands: <code>remove</code>, <code>attach</code>, <code>detach</code>, <code>split</code>, and <code>reguid</code>. In addition, it may break reservation boundaries if the pool lacks free space. The <code>zpool</code> <code>status</code> command indicates the existence of a checkpoint or the progress of discarding a checkpoint from a pool. <code>zpool</code> <code>list</code> can be used to check how much space the checkpoint takes from the pool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-d</code>, <code>--discard</code></dt> 
<dd>Discards an existing checkpoint from <var>pool</var>.</dd> 
<dt><code>-w</code>, <code>--wait</code></dt> 
<dd>Waits until the checkpoint has finished being discarded before returning.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zfs-snapshot(8), zpool-import(8), zpool-status(8)</p>
