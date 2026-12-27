---
title: "zpool-split(8)"
name: "zpool-split"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-split/"
description: "zpool-split – split devices off ZFS storage pool, creating new pool"
---

<p><code>zpool-split</code> – split devices off ZFS storage pool, creating new pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>split</code> [<code>-gLlnP</code>] [<code>-o</code> <var>property</var>=<var>value</var>]… [<code>-R</code> <var>root</var>] <var>pool newpool</var> [<var>device</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Splits devices off <var>pool</var> creating <var>newpool</var>. All vdevs in <var>pool</var> must be mirrors and the pool must not be in the process of resilvering. At the time of the split, <var>newpool</var> will be a replica of <var>pool</var>. By default, the last device in each mirror is split from <var>pool</var> to create <var>newpool</var>.</p>
<p>The optional device specification causes the specified device(s) to be included in the new <var>pool</var> and, should any devices remain unspecified, the last device in each mirror is used as would be by default.</p>
<dl> 
<dt><code>-g</code></dt> 
<dd>Display vdev GUIDs instead of the normal device names. These GUIDs can be used in place of device names for the zpool detach/offline/remove/replace commands.</dd> 
<dt><code>-L</code></dt> 
<dd>Display real paths for vdevs resolving all symbolic links. This can be used to look up the current block device name regardless of the /dev/disk/ path used to open it.</dd> 
<dt><code>-l</code></dt> 
<dd>Indicates that this command will request encryption keys for all encrypted datasets it attempts to mount as it is bringing the new pool online. Note that if any datasets have <b>keylocation</b>=<b>prompt</b>, this command will block waiting for the keys to be entered. Without this flag, encrypted datasets will be left unavailable until the keys are loaded.</dd> 
<dt><code>-n</code></dt> 
<dd>Do a dry-run (&quot;No-op&quot;) split: do not actually perform it. Print out the expected configuration of <var>newpool</var>.</dd> 
<dt><code>-P</code></dt> 
<dd>Display full paths for vdevs instead of only the last component of the path. This can be used in conjunction with the <code>-L</code> flag.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the specified property for <var>newpool</var>. See the zpoolprops(7) manual page for more information on the available pool properties.</dd> 
<dt><code>-R</code> <var>root</var></dt> 
<dd>Set <b>altroot</b> for <var>newpool</var> to <var>root</var> and automatically import it.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-import(8), zpool-list(8), zpool-remove(8)</p>
