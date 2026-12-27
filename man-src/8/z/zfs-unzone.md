---
title: "zfs-unzone(8)"
name: "zfs-unzone"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-unzone/"
description: "zfs-zone, zfs-unzone – attach and detach ZFS filesystems to user namespaces"
---

<p><code>zfs-zone</code>, <code>zfs-unzone</code> – attach and detach ZFS filesystems to user namespaces</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs <code>zone</code></code></td> <td><var>nsfile</var> <var>filesystem</var></td> </tr>
</table><table> <tr> <td><code>zfs <code>unzone</code></code></td> <td><var>nsfile</var> <var>filesystem</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>zone</code> <var>nsfile</var> <var>filesystem</var></dt> 
<dd>Attach the specified <var>filesystem</var> to the user namespace identified by <var>nsfile</var>. From now on this file system tree can be managed from within a user namespace if the <b>zoned</b> property has been set. <p>You cannot attach a zoned dataset's children to another user namespace. You can also not attach the root file system of the user namespace or any dataset which needs to be mounted before the zfs service is run inside the user namespace, as it would be attached unmounted until it is mounted from the service inside the user namespace.</p> <p>To allow management of the dataset from within a user namespace, the <b>zoned</b> property has to be set and the user namespaces needs access to the /dev/zfs device. The <b>quota</b> property cannot be changed from within a user namespace.</p> <p>After a dataset is attached to a user namespace and the <b>zoned</b> property is set, a zoned file system cannot be mounted outside the user namespace, since the user namespace administrator might have set the mount point to an unacceptable value.</p> </dd> 
<dt><code>zfs</code> <code>unzone</code> <var>nsfile</var> <var>filesystem</var></dt> 
<dd>Detach the specified <var>filesystem</var> from the user namespace identified by <var>nsfile</var>.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Delegating a Dataset to a User Namespace</h3>
<p>The following example delegates the <var>tank/users</var> dataset to a user namespace identified by user namespace file /proc/1234/ns/user.</p>
<p><code># <code>zfs</code> <code>zone</code> <var>/proc/1234/ns/user</var> <var>tank/users</var></code></p> <h2>SEE ALSO</h2>
<p>zfsprops(7)</p>
