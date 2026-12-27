---
title: "zfs-promote(8)"
name: "zfs-promote"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-promote/"
description: "zfs-promote – promote clone dataset to no longer depend on origin snapshot"
---

<p><code>zfs-promote</code> – promote clone dataset to no longer depend on origin snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>promote</code> <var>clone</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zfs</code> <code>promote</code> command makes it possible to destroy the dataset that the clone was created from. The clone parent-child dependency relationship is reversed, so that the origin dataset becomes a clone of the specified dataset.</p>
<p>The snapshot that was cloned, and any snapshots previous to this snapshot, are now owned by the promoted clone. The space they use moves from the origin dataset to the promoted clone, so enough space must be available to accommodate these snapshots. No new space is consumed by this operation, but the space accounting is adjusted. The promoted clone must not have any conflicting snapshot names of its own. The <code>zfs</code> <code>rename</code> subcommand can be used to rename any conflicting snapshots.</p> <h2>EXAMPLES</h2> <h3>Example 1: Promoting a ZFS Clone</h3>
<p>The following commands illustrate how to test out changes to a file system, and then replace the original file system with the changed one, using clones, clone promotion, and renaming:</p> <pre># <code>zfs</code> <code>create</code> <var>pool/project/production</var>
  populate /pool/project/production with data
# <code>zfs</code> <code>snapshot</code> <var>pool/project/production</var>@<var>today</var>
# <code>zfs</code> <code>clone</code> <var>pool/project/production@today pool/project/beta</var>
  make changes to /pool/project/beta and test them
# <code>zfs</code> <code>promote</code> <var>pool/project/beta</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/production pool/project/legacy</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/beta pool/project/production</var>
  once the legacy version is no longer needed, it can be destroyed
# <code>zfs</code> <code>destroy</code> <var>pool/project/legacy</var></pre> <h2>SEE ALSO</h2>
<p>zfs-clone(8), zfs-rename(8)</p>
