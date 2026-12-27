---
title: "zpool-attach(8)"
name: "zpool-attach"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-attach/"
description: "zpool-attach – attach new device to existing ZFS vdev"
---

<p><code>zpool-attach</code> – attach new device to existing ZFS vdev</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>attach</code> [<code>-fsw</code>] [<code>-o</code> <var>property</var>=<var>value</var>] <var>pool vdev new_device</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Attaches <var>new_device</var> to the existing <var>vdev</var>. The behavior differs depending on if the existing <var>vdev</var> is a RAID-Z device, or a mirror/plain device.</p>
<p>If the existing vdev is a mirror or plain device (e.g. specified as &quot;<code>sda</code>&quot; or &quot;<code>mirror-7</code>&quot;), the new device will be mirrored with the existing vdev, a resilver will be initiated, and the new device will contribute to additional redundancy once the resilver completes. If <var>vdev</var> is not currently part of a mirrored configuration, <var>device</var> automatically transforms into a two-way mirror of <var>device</var> and <var>new_device</var>. If <var>vdev</var> is part of a two-way mirror, attaching <var>new_device</var> creates a three-way mirror, and so on. In either case, <var>new_device</var> begins to resilver immediately and any running scrub is canceled.</p>
<p>If the existing vdev is a RAID-Z device (e.g. specified as &quot;<var>raidz2-0</var>&quot;), the new device will become part of that RAID-Z group. A &quot;raidz expansion&quot; will be initiated, and once the expansion completes, the new device will contribute additional space to the RAID-Z group. The expansion entails reading all allocated space from existing disks in the RAID-Z group, and rewriting it to the new disks in the RAID-Z group (including the newly added <var>device</var>). Its progress can be monitored with <code>zpool</code> <code>status</code>.</p>
<p>Data redundancy is maintained during and after the expansion. If a disk fails while the expansion is in progress, the expansion pauses until the health of the RAID-Z vdev is restored (e.g. by replacing the failed disk and waiting for reconstruction to complete). Expansion does not change the number of failures that can be tolerated without data loss (e.g. a RAID-Z2 is still a RAID-Z2 even after expansion). A RAID-Z vdev can be expanded multiple times.</p>
<p>After the expansion completes, old blocks retain their old data-to-parity ratio (e.g. 5-wide RAID-Z2 has 3 data and 2 parity) but distributed among the larger set of disks. New blocks will be written with the new data-to-parity ratio (e.g. a 5-wide RAID-Z2 which has been expanded once to 6-wide, has 4 data and 2 parity). However, the vdev's assumed parity ratio does not change, so slightly less space than is expected may be reported for newly-written blocks, according to <code>zfs</code> <code>list</code>, <code>df</code>, <code>ls</code> <code>-s</code>, and similar tools.</p>
<p>A pool-wide scrub is initiated at the end of the expansion in order to verify the checksums of all blocks which have been copied during the expansion.</p>
<dl> 
<dt><code>-f</code></dt> 
<dd>Forces use of <var>new_device</var>, even if it appears to be in use. Not all vdevs can be overridden in this manner.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the given pool properties. See the zpoolprops(7) manual page for a list of valid properties that can be set. The only property supported at the moment is <b>ashift</b>.</dd> 
<dt><code>-s</code></dt> 
<dd>When attaching to a mirror or plain vdev, the <var>new_device</var> is reconstructed sequentially to restore redundancy as quickly as possible. Checksums are not verified during sequential reconstruction so a scrub is started when the resilver completes.</dd> 
<dt><code>-w</code></dt> 
<dd>Waits until <var>new_device</var> has finished resilvering or expanding before returning.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-add(8), zpool-detach(8), zpool-import(8), zpool-initialize(8), zpool-online(8), zpool-replace(8), zpool-resilver(8)</p>
