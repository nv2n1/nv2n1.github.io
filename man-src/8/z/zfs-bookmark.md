---
title: "zfs-bookmark(8)"
name: "zfs-bookmark"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-bookmark/"
description: "zfs-bookmark – create bookmark of ZFS snapshot"
---

<p><code>zfs-bookmark</code> – create bookmark of ZFS snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>bookmark</code> <var>snapshot</var>|<var>bookmark</var> <var>newbookmark</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Creates a new bookmark of the given snapshot or bookmark. Bookmarks mark the point in time when the snapshot was created, and can be used as the incremental source for a <code>zfs</code> <code>send</code>.</p>
<p>When creating a bookmark from an existing redaction bookmark, the resulting bookmark is <i>not</i> a redaction bookmark.</p>
<p>This feature must be enabled to be used. See zpool-features(7) for details on ZFS feature flags and the <b>bookmarks</b> feature.</p> <h2>EXAMPLES</h2> <h3>Example 1: Creating a bookmark</h3>
<p>The following example creates a bookmark to a snapshot. This bookmark can then be used instead of a snapshot in send streams.</p>
<p><code># <code>zfs</code> <code>bookmark</code> <var>rpool</var>@<var>snapshot rpool</var>#<var>bookmark</var></code></p> <h2>SEE ALSO</h2>
<p>zfs-destroy(8), zfs-send(8), zfs-snapshot(8)</p>
