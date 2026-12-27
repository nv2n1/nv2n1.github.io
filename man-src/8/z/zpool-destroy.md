---
title: "zpool-destroy(8)"
name: "zpool-destroy"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-destroy/"
description: "zpool-destroy – destroy ZFS storage pool"
---

<p><code>zpool-destroy</code> – destroy ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>destroy</code> [<code>-f</code>] <var>pool</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Destroys the given pool, freeing up any devices for other use. This command tries to unmount any active datasets before destroying the pool.</p>
<dl> 
<dt><code>-f</code></dt> 
<dd>Forcefully unmount all active datasets.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Destroying a ZFS Storage Pool</h3>
<p>The following command destroys the pool <var>tank</var> and any datasets contained within:</p>
<p><code># <code>zpool</code> <code>destroy</code> <code>-f</code> <var>tank</var></code></p>
