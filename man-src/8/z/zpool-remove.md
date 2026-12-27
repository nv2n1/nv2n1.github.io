---
title: "zpool-remove(8)"
name: "zpool-remove"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-remove/"
description: "zpool-remove – remove devices from ZFS storage pool"
---

<p><code>zpool-remove</code> – remove devices from ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>remove</code> [<code>-npw</code>] <var>pool</var> <var>device</var>…</td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>remove</code> <code>-s</code> <var>pool</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zpool</code> <code>remove</code> [<code>-npw</code>] <var>pool</var> <var>device</var>…</dt> 
<dd>Removes the specified device from the pool. This command supports removing hot spare, cache, log, and both mirrored and non-redundant primary top-level vdevs, including dedup and special vdevs. <p>Top-level vdevs can only be removed if the primary pool storage does not contain a top-level raidz or draid vdev, all top-level vdevs have the same ashift size, and the keys for all encrypted datasets are loaded.</p> <p>Removing a top-level vdev reduces the total amount of space in the storage pool. The specified device will be evacuated by copying all allocated space from it to the other devices in the pool. In this case, the <code>zpool</code> <code>remove</code> command initiates the removal and returns, while the evacuation continues in the background. The removal progress can be monitored with <code>zpool</code> <code>status</code>. If an I/O error is encountered during the removal process it will be canceled. The <b>device_removal</b> feature flag must be enabled to remove a top-level vdev, see zpool-features(7).</p> <p>A mirrored top-level device (log or data) can be removed by specifying the top- level mirror for the same. Non-log devices or data devices that are part of a mirrored configuration can be removed using the <code>zpool</code> <code>detach</code> command.</p> <dl> 
<dt><code>-n</code></dt> 
<dd>Do not actually perform the removal (&quot;No-op&quot;). Instead, print the estimated amount of memory that will be used by the mapping table after the removal completes. This is nonzero only for top-level vdevs.</dd> </dl> <dl> 
<dt><code>-p</code></dt> 
<dd>Used in conjunction with the <code>-n</code> flag, displays numbers as parsable (exact) values.</dd> 
<dt><code>-w</code></dt> 
<dd>Waits until the removal has completed before returning.</dd> </dl> </dd> 
<dt><code>zpool</code> <code>remove</code> <code>-s</code> <var>pool</var></dt> 
<dd>Stops and cancels an in-progress removal of a top-level vdev.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Removing a Mirrored top-level (Log or Data) Device</h3>
<p>The following commands remove the mirrored log device <b>mirror-2</b> and mirrored top-level data device <b>mirror-1</b>.</p>
<p>Given this configuration:</p> <pre>  pool: tank
 state: ONLINE
 scrub: none requested
config:

         NAME        STATE     READ WRITE CKSUM
         tank        ONLINE       0     0     0
           mirror-0  ONLINE       0     0     0
             sda     ONLINE       0     0     0
             sdb     ONLINE       0     0     0
           mirror-1  ONLINE       0     0     0
             sdc     ONLINE       0     0     0
             sdd     ONLINE       0     0     0
         logs
           mirror-2  ONLINE       0     0     0
             sde     ONLINE       0     0     0
             sdf     ONLINE       0     0     0</pre> <p>The command to remove the mirrored log <var>mirror-2</var> is:</p>
<p><code># <code>zpool</code> <code>remove</code> <var>tank mirror-2</var></code></p>
<p>At this point, the log device no longer exists (both sides of the mirror have been removed):</p> <pre>  pool: tank
 state: ONLINE
  scan: none requested
config:

        NAME        STATE     READ WRITE CKSUM
        tank        ONLINE       0     0     0
          mirror-0  ONLINE       0     0     0
            sda     ONLINE       0     0     0
            sdb     ONLINE       0     0     0
          mirror-1  ONLINE       0     0     0
            sdc     ONLINE       0     0     0
            sdd     ONLINE       0     0     0</pre> <p>The command to remove the mirrored data <var>mirror-1</var> is:</p>
<p><code># <code>zpool</code> <code>remove</code> <var>tank mirror-1</var></code></p>
<p>After <var>mirror-1</var> has been evacuated, the pool remains redundant, but the total amount of space is reduced:</p> <pre>  pool: tank
 state: ONLINE
  scan: none requested
config:

        NAME        STATE     READ WRITE CKSUM
        tank        ONLINE       0     0     0
          mirror-0  ONLINE       0     0     0
            sda     ONLINE       0     0     0
            sdb     ONLINE       0     0     0</pre> <h2>SEE ALSO</h2>
<p>zpool-add(8), zpool-detach(8), zpool-labelclear(8), zpool-offline(8), zpool-replace(8), zpool-split(8)</p>
