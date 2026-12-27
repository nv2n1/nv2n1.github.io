---
title: "zpool-export(8)"
name: "zpool-export"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-export/"
description: "zpool-export – export ZFS storage pools"
---

<p><code>zpool-export</code> – export ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>export</code> [<code>-f</code>] <code>-a</code>|<var>pool</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Exports the given pools from the system. All devices are marked as exported, but are still considered in use by other subsystems. The devices can be moved between systems (even those of different endianness) and imported as long as a sufficient number of devices are present.</p>
<p>Before exporting the pool, all datasets within the pool are unmounted. A pool can not be exported if it has a shared spare that is currently being used.</p>
<p>For pools to be portable, you must give the <code>zpool</code> command whole disks, not just partitions, so that ZFS can label the disks with portable EFI labels. Otherwise, disk drivers on platforms of different endianness will not recognize the disks.</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Exports all pools imported on the system.</dd> 
<dt><code>-f</code></dt> 
<dd>Forcefully unmount all datasets, and allow export of pools with active shared spares. <p>This command will forcefully export the pool even if it has a shared spare that is currently being used. This may lead to potential data corruption.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Exporting a ZFS Storage Pool</h3>
<p>The following command exports the devices in pool <var>tank</var> so that they can be relocated or later imported:</p>
<p><code># <code>zpool</code> <code>export</code> <var>tank</var></code></p> <h2>SEE ALSO</h2>
<p>zpool-import(8)</p>
