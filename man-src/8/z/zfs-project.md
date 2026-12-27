---
title: "zfs-project(8)"
name: "zfs-project"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-project/"
description: "zfs-project – manage projects in ZFS filesystem"
---

<p><code>zfs-project</code> – manage projects in ZFS filesystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>project</code> [<code>-d</code>|<code>-r</code>] <var>file</var>|<var>directory</var>…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>project</code> <code>-C</code> [<code>-kr</code>] <var>file</var>|<var>directory</var>…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>project</code> <code>-c</code> [<code>-0</code>] [<code>-d</code>|<code>-r</code>] [<code>-p</code> <var>id</var>] <var>file</var>|<var>directory</var>…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>project</code> [<code>-p</code> <var>id</var>] [<code>-rs</code>] <var>file</var>|<var>directory</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>project</code> [<code>-d</code>|<code>-r</code>] <var>file</var>|<var>directory</var>…</dt> 
<dd>List project identifier (ID) and inherit flag of files and directories. <dl> 
<dt><code>-d</code></dt> 
<dd>Show the directory project ID and inherit flag, not its children.</dd> 
<dt><code>-r</code></dt> 
<dd>List subdirectories recursively.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>project</code> <code>-C</code> [<code>-kr</code>] <var>file</var>|<var>directory</var>…</dt> 
<dd>Clear project inherit flag and/or ID on the files and directories. <dl> 
<dt><code>-k</code></dt> 
<dd>Keep the project ID unchanged. If not specified, the project ID will be reset to zero.</dd> 
<dt><code>-r</code></dt> 
<dd>Clear subdirectories' flags recursively.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>project</code> <code>-c</code> [<code>-0</code>] [<code>-d</code>|<code>-r</code>] [<code>-p</code> <var>id</var>] <var>file</var>|<var>directory</var>…</dt> 
<dd>Check project ID and inherit flag on the files and directories: report entries without the project inherit flag, or with project IDs different from the target directory's project ID or the one specified with <code>-p</code>. <dl> 
<dt><code>-0</code></dt> 
<dd>Delimit filenames with a NUL byte instead of newline, don't output diagnoses.</dd> 
<dt><code>-d</code></dt> 
<dd>Check the directory project ID and inherit flag, not its children.</dd> 
<dt><code>-p</code> <var>id</var></dt> 
<dd>Compare to <var>id</var> instead of the target files and directories' project IDs.</dd> 
<dt><code>-r</code></dt> 
<dd>Check subdirectories recursively.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>project</code> <code>-p</code> <var>id</var> [<code>-rs</code>] <var>file</var>|<var>directory</var>…</dt> 
<dd>Set project ID and/or inherit flag on the files and directories. <dl> 
<dt><code>-p</code> <var>id</var></dt> 
<dd>Set the project ID to the given value.</dd> 
<dt><code>-r</code></dt> 
<dd>Set on subdirectories recursively.</dd> 
<dt><code>-s</code></dt> 
<dd>Set project inherit flag on the given files and directories. This is usually used for setting up tree quotas with <code>-r</code>. In that case, the directory's project ID will be set for all its descendants, unless specified explicitly with <code>-p</code>.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p>zfs-projectspace(8)</p>
