---
title: "zpool-add(8)"
name: "zpool-add"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-add/"
description: "zpool-add – add vdevs to ZFS storage pool"
---

<p><code>zpool-add</code> – add vdevs to ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>add</code> [<code>-fgLnP</code>] [<code>--allow-in-use</code> <code>--allow-replication-mismatch</code> <code>--allow-ashift-mismatch</code>] [<code>-o</code> <var>property</var>=<var>value</var>] <var>pool vdev</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Adds the specified virtual devices to the given pool. The <var>vdev</var> specification is described in the <i>Virtual Devices</i> section of zpoolconcepts(7). The behavior of the <code>-f</code> option, and the device checks performed are described in the <code>zpool</code> <code>create</code> subcommand.</p>
<dl> 
<dt><code>-f</code></dt> 
<dd>Forces use of <var>vdev</var>s, even if they appear in use, have conflicting ashift values, or specify a conflicting replication level. Not all devices can be overridden in this manner.</dd> 
<dt><code>-g</code></dt> 
<dd>Display <var>vdev</var>, GUIDs instead of the normal device names. These GUIDs can be used in place of device names for the zpool detach/offline/remove/replace commands.</dd> 
<dt><code>-L</code></dt> 
<dd>Display real paths for <var>vdev</var>s resolving all symbolic links. This can be used to look up the current block device name regardless of the /dev/disk path used to open it.</dd> 
<dt><code>-n</code></dt> 
<dd>Displays the configuration that would be used without actually adding the <var>vdev</var>s. The actual pool creation can still fail due to insufficient privileges or device sharing.</dd> 
<dt><code>-P</code></dt> 
<dd>Display real paths for <var>vdev</var>s instead of only the last component of the path. This can be used in conjunction with the <code>-L</code> flag.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the given pool properties. See the zpoolprops(7) manual page for a list of valid properties that can be set. The only property supported at the moment is <b>ashift</b>.</dd> 
<dt><code>--allow-ashift-mismatch</code></dt> 
<dd>Disable the ashift validation which allows mismatched ashift values in the pool. Adding top-level <var>vdev</var>s with different sector sizes will prohibit future device removal operations, see zpool-remove(8).</dd> 
<dt><code>--allow-in-use</code></dt> 
<dd>Allow vdevs to be added even if they might be in use in another pool.</dd> 
<dt><code>--allow-replication-mismatch</code></dt> 
<dd>Allow vdevs with conflicting replication levels to be added to the pool.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Adding a Mirror to a ZFS Storage Pool</h3>
<p>The following command adds two mirrored disks to the pool <var>tank</var>, assuming the pool is already made up of two-way mirrors. The additional space is immediately available to any datasets within the pool.</p>
<p><code># <code>zpool</code> <code>add</code> <var>tank</var> <b>mirror</b> sda sdb</code></p> <h3>Example 2: Adding Cache Devices to a ZFS Pool</h3>
<p>The following command adds two disks for use as cache devices to a ZFS storage pool:</p>
<p><code># <code>zpool</code> <code>add</code> <var>pool</var> <b>cache</b> sdc sdd</code></p>
<p>Once added, the cache devices gradually fill with content from main memory. Depending on the size of your cache devices, it could take over an hour for them to fill. Capacity and reads can be monitored using the <code>iostat</code> subcommand as follows:</p>
<p><code># <code>zpool</code> <code>iostat</code> <code>-v</code> <var>pool 5</var></code></p> <h2>SEE ALSO</h2>
<p>zpool-attach(8), zpool-import(8), zpool-initialize(8), zpool-online(8), zpool-remove(8)</p>
