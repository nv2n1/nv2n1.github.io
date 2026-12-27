---
title: "zpool-reguid(8)"
name: "zpool-reguid"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-reguid/"
description: "zpool-reguid – generate new unique identifier for ZFS storage pool"
---

<p><code>zpool-reguid</code> – generate new unique identifier for ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>reguid</code> [<code>-g</code> <var>guid</var>] <var>pool</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Generates a new unique identifier for the pool. You must ensure that all devices in this pool are online and healthy before performing this action.</p>
<dl> 
<dt><code>-g</code> <var>guid</var></dt> 
<dd>Set the pool GUID to the provided value. The GUID can be any 64-bit value accepted by <a href="/docs/linux/man/3-strtoull/">strtoull</a>(3) in base 10. <code>zpool-reguid</code> will return an error if the provided GUID is already in use.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-export(8), zpool-import(8)</p>
