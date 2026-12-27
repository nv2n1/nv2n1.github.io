---
title: "zpool-offline(8)"
name: "zpool-offline"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-offline/"
description: "zpool-offline – take physical devices offline in ZFS storage pool"
---

<p><code>zpool-offline</code> – take physical devices offline in ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>offline</code> [<code>-</code><b>-power</b>|[<code>-</code><b>ft</b>]] <var>pool</var> <var>device</var>…</td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>online</code> [<code>-</code><b>-power</b>] [<code>-</code><b>e</b>] <var>pool</var> <var>device</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zpool</code> <code>offline</code> [<code>-</code><b>-power</b>|[<code>-</code><b>ft</b>]] <var>pool</var> <var>device</var>…</dt> 
<dd>Takes the specified physical device offline. While the <var>device</var> is offline, no attempt is made to read or write to the device. This command is not applicable to spares. <dl> 
<dt><code>--power</code></dt> 
<dd>Power off the device's slot in the storage enclosure. This flag currently works on Linux only</dd> 
<dt><code>-f</code></dt> 
<dd>Force fault. Instead of offlining the disk, put it into a faulted state. The fault will persist across imports unless the <code>-t</code> flag was specified.</dd> 
<dt><code>-t</code></dt> 
<dd>Temporary. Upon reboot, the specified physical device reverts to its previous state.</dd> </dl> </dd> 
<dt><code>zpool</code> <code>online</code> [<code>--power</code>] [<code>-e</code>] <var>pool</var> <var>device</var>…</dt> 
<dd>Brings the specified physical device online. This command is not applicable to spares. <dl> 
<dt><code>--power</code></dt> 
<dd>Power on the device's slot in the storage enclosure and wait for the device to show up before attempting to online it. Alternatively, you can set the <b>ZPOOL_AUTO_POWER_ON_SLOT</b> environment variable to always enable this behavior. This flag currently works on Linux only</dd> 
<dt><code>-e</code></dt> 
<dd>Expand the device to use all available space. If the device is part of a mirror or raidz then all devices must be expanded before the new space will become available to the pool.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-detach(8), zpool-remove(8), zpool-reopen(8), zpool-resilver(8)</p>
