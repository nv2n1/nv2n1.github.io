---
title: "zpool-upgrade(8)"
name: "zpool-upgrade"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-upgrade/"
description: "zpool-upgrade – manage version and feature flags of ZFS storage pools"
---

<p><code>zpool-upgrade</code> – manage version and feature flags of ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>upgrade</code></td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>upgrade</code> <code>-v</code></td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>upgrade</code> [<code>-V</code> <var>version</var>] <code>-a</code>|<var>pool</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zpool</code> <code>upgrade</code></dt> 
<dd>Displays pools which do not have all supported features enabled and pools formatted using a legacy ZFS version number. These pools can continue to be used, but some features may not be available. Use <code>zpool</code> <code>upgrade</code> <code>-a</code> to enable all features on all pools (subject to the <code>-o</code> <b>compatibility</b> property).</dd> 
<dt><code>zpool</code> <code>upgrade</code> <code>-v</code></dt> 
<dd>Displays legacy ZFS versions supported by this version of ZFS. See zpool-features(7) for a description of features supported by this version of ZFS.</dd> 
<dt><code>zpool</code> <code>upgrade</code> [<code>-V</code> <var>version</var>] <code>-a</code>|<var>pool</var>…</dt> 
<dd>Enables all supported features on the given pool. <p>If the pool has specified compatibility feature sets using the <code>-o</code> <b>compatibility</b> property, only the features present in all requested compatibility sets will be enabled. If this property is set to <var>legacy</var> then no upgrade will take place.</p> <p>Once this is done, the pool will no longer be accessible on systems that do not support feature flags. See zpool-features(7) for details on compatibility with systems that support feature flags, but do not support all features enabled on the pool.</p> <dl> 
<dt><code>-a</code></dt> 
<dd>Enables all supported features (from specified compatibility sets, if any) on all pools.</dd> 
<dt><code>-V</code> <var>version</var></dt> 
<dd>Upgrade to the specified legacy version. If specified, no features will be enabled on the pool. This option can only be used to increase the version number up to the last supported legacy version number.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Upgrading All ZFS Storage Pools to the Current Version</h3>
<p>The following command upgrades all ZFS Storage pools to the current version of the software:</p> <pre># <code>zpool</code> <code>upgrade</code> <code>-a</code>
This system is currently running ZFS version 2.</pre> <h2>SEE ALSO</h2>
<p>zpool-features(7), zpoolconcepts(7), zpoolprops(7), zpool-history(8)</p>
