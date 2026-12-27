---
title: "zpool-detach(8)"
name: "zpool-detach"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-detach/"
description: "zpool-detach – detach device from ZFS mirror"
---

<p><code>zpool-detach</code> – detach device from ZFS mirror</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>detach</code> <var>pool device</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Detaches <var>device</var> from a mirror. The operation is refused if there are no other valid replicas of the data. If <var>device</var> may be re-added to the pool later on then consider the <code>zpool</code> <code>offline</code> command instead.</p> <h2>SEE ALSO</h2>
<p>zpool-attach(8), zpool-labelclear(8), zpool-offline(8), zpool-remove(8), zpool-replace(8), zpool-split(8)</p>
