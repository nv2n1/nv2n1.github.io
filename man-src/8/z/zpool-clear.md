---
title: "zpool-clear(8)"
name: "zpool-clear"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-clear/"
description: "zpool-clear – clear device errors in ZFS storage pool"
---

<p><code>zpool-clear</code> – clear device errors in ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>clear</code> [<code>--power</code>] <var>pool</var> [<var>device</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Clears device errors in a pool. If no arguments are specified, all device errors within the pool are cleared. If one or more devices is specified, only those errors associated with the specified device or devices are cleared.</p>
<p>If the pool was suspended it will be brought back online provided the devices can be accessed. Pools with <b>multihost</b> enabled which have been suspended cannot be resumed when there is evidence that the pool was imported by another host. The same checks performed during an import will be applied before the clear proceeds.</p>
<dl> 
<dt><code>--power</code></dt> 
<dd>Power on the devices's slot in the storage enclosure and wait for the device to show up before attempting to clear errors. This is done on all the devices specified. Alternatively, you can set the <b>ZPOOL_AUTO_POWER_ON_SLOT</b> environment variable to always enable this behavior. Note: This flag currently works on Linux only.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zdb(8), zpool-reopen(8), zpool-status(8)</p>
