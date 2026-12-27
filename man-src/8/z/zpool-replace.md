---
title: "zpool-replace(8)"
name: "zpool-replace"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-replace/"
description: "zpool-replace – replace one device with another in ZFS storage pool"
---

<p><code>zpool-replace</code> – replace one device with another in ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>replace</code> [<code>-fsw</code>] [<code>-o</code> <var>property</var>=<var>value</var>] <var>pool</var> <var>device</var> [<var>new-device</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Replaces <var>device</var> with <var>new-device</var>. This is equivalent to attaching <var>new-device</var>, waiting for it to resilver, and then detaching <var>device</var>. Any in progress scrub will be canceled.</p>
<p>The size of <var>new-device</var> must be greater than or equal to the minimum size of all the devices in a mirror or raidz configuration.</p>
<p><var>new-device</var> is required if the pool is not redundant. If <var>new-device</var> is not specified, it defaults to <var>device</var>. This form of replacement is useful after an existing disk has failed and has been physically replaced. In this case, the new disk may have the same /dev path as the old device, even though it is actually a different disk. ZFS recognizes this.</p>
<dl> 
<dt><code>-f</code></dt> 
<dd>Forces use of <var>new-device</var>, even if it appears to be in use. Not all devices can be overridden in this manner.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the given pool properties. See the zpoolprops(7) manual page for a list of valid properties that can be set. The only property supported at the moment is <b>ashift</b>.</dd> 
<dt><code>-s</code></dt> 
<dd>The <var>new-device</var> is reconstructed sequentially to restore redundancy as quickly as possible. Checksums are not verified during sequential reconstruction so a scrub is started when the resilver completes. Sequential reconstruction is not supported for raidz configurations.</dd> 
<dt><code>-w</code></dt> 
<dd>Waits until the replacement has completed before returning.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-detach(8), zpool-initialize(8), zpool-online(8), zpool-resilver(8)</p>
