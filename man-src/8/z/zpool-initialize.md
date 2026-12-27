---
title: "zpool-initialize(8)"
name: "zpool-initialize"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-initialize/"
description: "zpool-initialize – write to unallocated regions of ZFS storage pool"
---

<p><code>zpool-initialize</code> – write to unallocated regions of ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>initialize</code> [<code>-c</code>|<code>-s</code> |<code>-u</code>] [<code>-w</code>] <code>-a</code>|<var>pool</var> [<var>device</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Begins initializing by writing to all unallocated regions on the specified devices, or all eligible devices in the pool if no individual devices are specified. Only leaf data or log devices may be initialized.</p>
<dl> 
<dt><code>-a</code>, <code>--all</code></dt> 
<dd>Begin, cancel, suspend initializing on all pools.</dd> 
<dt><code>-c</code>, <code>--cancel</code></dt> 
<dd>Cancel initializing on the specified devices, or all eligible devices if none are specified. If one or more target devices are invalid or are not currently being initialized, the command will fail and no cancellation will occur on any device.</dd> 
<dt><code>-s</code>, <code>--suspend</code></dt> 
<dd>Suspend initializing on the specified devices, or all eligible devices if none are specified. If one or more target devices are invalid or are not currently being initialized, the command will fail and no suspension will occur on any device. Initializing can then be resumed by running <code>zpool</code> <code>initialize</code> with no flags on the relevant target devices.</dd> 
<dt><code>-u</code>, <code>--uninit</code></dt> 
<dd>Clears the initialization state on the specified devices, or all eligible devices if none are specified. If the devices are being actively initialized the command will fail. After being cleared <code>zpool</code> <code>initialize</code> with no flags can be used to re-initialize all unallocated regions on the relevant target devices.</dd> 
<dt><code>-w</code>, <code>--wait</code></dt> 
<dd>Wait until the devices have finished initializing before returning.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-add(8), zpool-attach(8), zpool-create(8), zpool-online(8), zpool-replace(8), zpool-trim(8)</p>
