---
title: "zpool-trim(8)"
name: "zpool-trim"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-trim/"
description: "zpool-trim – initiate TRIM of free space in ZFS storage pool"
---

<p><code>zpool-trim</code> – initiate TRIM of free space in ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>trim</code> [<code>-dw</code>] [<code>-r</code> <var>rate</var>] [<code>-c</code>|<code>-s</code>] <code>-a</code>|<var>pool</var> [<var>device</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Initiates an immediate on-demand TRIM operation for all of the free space in a pool. This operation informs the underlying storage devices of all blocks in the pool which are no longer allocated and allows thinly provisioned devices to reclaim the space.</p>
<p>A manual on-demand TRIM operation can be initiated irrespective of the <b>autotrim</b> pool property setting. See the documentation for the <b>autotrim</b> property above for the types of vdev devices which can be trimmed.</p>
<dl> 
<dt><code>-a</code>, <code>--all</code></dt> 
<dd>Perform TRIM operation on all pools.</dd> 
<dt><code>-d</code>, <code>--secure</code></dt> 
<dd>Causes a secure TRIM to be initiated. When performing a secure TRIM, the device guarantees that data stored on the trimmed blocks has been erased. This requires support from the device and is not supported by all SSDs.</dd> 
<dt><code>-r</code>, <code>--rate</code> <var>rate</var></dt> 
<dd>Controls the rate at which the TRIM operation progresses. Without this option TRIM is executed as quickly as possible. The rate, expressed in bytes per second, is applied on a per-vdev basis and may be set differently for each leaf vdev.</dd> 
<dt><code>-c</code>, <code>--cancel</code></dt> 
<dd>Cancel trimming on the specified devices, or all eligible devices if none are specified. If one or more target devices are invalid or are not currently being trimmed, the command will fail and no cancellation will occur on any device.</dd> 
<dt><code>-s</code>, <code>--suspend</code></dt> 
<dd>Suspend trimming on the specified devices, or all eligible devices if none are specified. If one or more target devices are invalid or are not currently being trimmed, the command will fail and no suspension will occur on any device. Trimming can then be resumed by running <code>zpool</code> <code>trim</code> with no flags on the relevant target devices.</dd> 
<dt><code>-w</code>, <code>--wait</code></dt> 
<dd>Wait until the devices are done being trimmed before returning.</dd>
</dl> <h2>PERIODIC TRIM</h2>
<p>On machines using systemd, trim timers can be enabled on a per-pool basis. <code>weekly</code> and <code>monthly</code> timer units are provided.</p>
<dl> 
 
<dd><code>systemctl</code> <code>enable</code> <code>zfs-trim-<i>weekly</i><b>@</b><i>rpool</i><b>.timer</b></code> <code><b>--now</b></code></dd> 
 
<dd><code><b>systemctl</b></code> <code><b>enable</b></code> <code><b>zfs-trim-</b><i>monthly</i><b>@</b><i>otherpool</i><b>.timer</b></code> <code><b>--now</b></code></dd>
</dl>
<p><b>On Debian systems, a periodic TRIM is additionally run for all online pools</b> <b>on the first Sunday of each month, without enabling any per-pool timer.</b> <b>Whether a given pool is trimmed is controlled by the</b> <b><b>org.debian:periodic-trim</b></b> <b>user property on the pool's root dataset, which accepts</b> <b><b>auto</b></b> <b>(</b><b>the default, same as unset</b><b>)</b><b>,</b> <b><b>enable</b></b><b>,</b> <b>or</b> <b><b>disable</b></b><b>.</b> <b>In</b> <b><b>auto</b></b> <b>mode only devices whose TRIM support is known to be safe are trimmed; see</b> <b>/usr/share/doc/zfsutils-linux/README.Debian</b> <b>for the device classification rules and other details.</b></p> <h2><b>SEE ALSO</b></h2>
<p><b>systemd.timer</b><b>(</b><b>5</b><b>)</b><b>,</b> <b>zpoolprops</b><b>(</b><b>7</b><b>)</b><b>,</b> <b>zpool-initialize</b><b>(</b><b>8</b><b>)</b><b>,</b> <b>zpool-wait</b><b>(</b><b>8</b><b>)</b></p>
