---
title: "zfs-diff(8)"
name: "zfs-diff"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-diff/"
description: "zfs-diff – show difference between ZFS snapshots"
---

<p><code>zfs-diff</code> – show difference between ZFS snapshots</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>diff</code> [<code>-FHth</code>] <var>snapshot</var> <var>snapshot</var>|<var>filesystem</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Display the difference between a snapshot of a given filesystem and another snapshot of that filesystem from a later time or the current contents of the filesystem. The first column is a character indicating the type of change, the other columns indicate pathname, new pathname (in case of rename), change in link count, and optionally file type and/or change time. The types of change are:</p> <dl> 
<dt><b>-</b></dt> 
<dd>The path has been removed</dd> 
<dt><b>+</b></dt> 
<dd>The path has been created</dd> 
<dt><b>M</b></dt> 
<dd>The path has been modified</dd> 
<dt><b>R</b></dt> 
<dd>The path has been renamed</dd>
</dl> <dl> 
<dt><code>-F</code></dt> 
<dd>Display an indication of the type of file, in a manner similar to the <code>-F</code> option of <a href="/docs/linux/man/1-ls/">ls</a>(1). <dl> 
<dt><b>B</b></dt> 
<dd>Block device</dd> 
<dt><b>C</b></dt> 
<dd>Character device</dd> 
<dt><b>/</b></dt> 
<dd>Directory</dd> 
<dt><b>&gt;</b></dt> 
<dd>Door</dd> 
<dt><b>|</b></dt> 
<dd>Named pipe</dd> 
<dt><b>@</b></dt> 
<dd>Symbolic link</dd> 
<dt><b>P</b></dt> 
<dd>Event port</dd> 
<dt><b>=</b></dt> 
<dd>Socket</dd> 
<dt><b>F</b></dt> 
<dd>Regular file</dd> </dl> </dd> 
<dt><code>-H</code></dt> 
<dd>Give more parsable tab-separated output, without header lines and without arrows.</dd> 
<dt><code>-t</code></dt> 
<dd>Display the path's inode change time as the first column of output.</dd> 
<dt><code>-h</code></dt> 
<dd>Do not <b>\0</b><var>ooo</var>-escape non-ASCII paths.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Showing the differences between a snapshot and a ZFS Dataset</h3>
<p>The following example shows how to see what has changed between a prior snapshot of a ZFS dataset and its current state. The <code>-F</code> option is used to indicate type information for the files affected.</p> <pre># <code>zfs</code> <code>diff</code> <code>-F</code> <var>tank/test@before tank/test</var>
M       /       /tank/test/
M       F       /tank/test/linked      (+1)
R       F       /tank/test/oldname -&gt; /tank/test/newname
-       F       /tank/test/deleted
+       F       /tank/test/created
M       F       /tank/test/modified</pre> <h2>SEE ALSO</h2>
<p>zfs-snapshot(8)</p>
