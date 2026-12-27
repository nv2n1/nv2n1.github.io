---
title: "zpool-labelclear(8)"
name: "zpool-labelclear"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-labelclear/"
description: "zpool-labelclear – remove ZFS label information from device"
---

<p><code>zpool-labelclear</code> – remove ZFS label information from device</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>labelclear</code> [<code>-f</code>] <var>device</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Removes ZFS label information from the specified <var>device</var>. If the <var>device</var> is a cache device, it also removes the L2ARC header (persistent L2ARC). The <var>device</var> must not be part of an active pool configuration.</p>
<dl> 
<dt><code>-f</code></dt> 
<dd>Treat exported or foreign devices as inactive.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-destroy(8), zpool-detach(8), zpool-remove(8), zpool-replace(8)</p>
