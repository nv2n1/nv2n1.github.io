---
title: "zfs-release(8)"
name: "zfs-release"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-release/"
description: "zfs-hold – hold ZFS snapshots to prevent their removal"
---

<p><code>zfs-hold</code> – hold ZFS snapshots to prevent their removal</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>hold</code> [<code>-r</code>] <var>tag</var> <var>snapshot</var>…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>holds</code> [<code>-rHp</code>] <var>snapshot</var>…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>release</code> [<code>-r</code>] <var>tag</var> <var>snapshot</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>hold</code> [<code>-r</code>] <var>tag</var> <var>snapshot</var>…</dt> 
<dd>Adds a single reference, named with the <var>tag</var> argument, to the specified snapshots. Each snapshot has its own tag namespace, and tags must be unique within that space. <p>If a hold exists on a snapshot, attempts to destroy that snapshot by using the <code>zfs</code> <code>destroy</code> command return <b>EBUSY</b>.</p> <dl> 
<dt><code>-r</code></dt> 
<dd>Specifies that a hold with the given tag is applied recursively to the snapshots of all descendent file systems.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>holds</code> [<code>-rHp</code>] <var>snapshot</var>…</dt> 
<dd>Lists all existing user references for the given snapshot or snapshots. <dl> 
<dt><code>-r</code></dt> 
<dd>Lists the holds that are set on the named descendent snapshots, in addition to listing the holds on the named snapshot.</dd> 
<dt><code>-H</code></dt> 
<dd>Do not print headers, use tab-delimited output.</dd> 
<dt><code>-p</code></dt> 
<dd>Prints holds timestamps as Unix epoch timestamps.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>release</code> [<code>-r</code>] <var>tag</var> <var>snapshot</var>…</dt> 
<dd>Removes a single reference, named with the <var>tag</var> argument, from the specified snapshot or snapshots. The tag must already exist for each snapshot. If a hold exists on a snapshot, attempts to destroy that snapshot by using the <code>zfs</code> <code>destroy</code> command return <b>EBUSY</b>. <dl> 
<dt><code>-r</code></dt> 
<dd>Recursively releases a hold with the given tag on the snapshots of all descendent file systems.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p>zfs-destroy(8)</p>
