---
title: "zfs-projectspace(8)"
name: "zfs-projectspace"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-projectspace/"
description: "zfs-userspace – display space and quotas of ZFS dataset"
---

<p><code>zfs-userspace</code> – display space and quotas of ZFS dataset</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>userspace</code> [<code>-Hinp</code>] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>field</var>]… [<code>-S</code> <var>field</var>]… [<code>-t</code> <var>type</var>[,<var>type</var>]…] <var>filesystem</var>|<var>snapshot</var>|<var>path</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>groupspace</code> [<code>-Hinp</code>] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>field</var>]… [<code>-S</code> <var>field</var>]… [<code>-t</code> <var>type</var>[,<var>type</var>]…] <var>filesystem</var>|<var>snapshot</var>|<var>path</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>projectspace</code> [<code>-Hp</code>] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>field</var>]… [<code>-S</code> <var>field</var>]… <var>filesystem</var>|<var>snapshot</var>|<var>path</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>userspace</code> [<code>-Hinp</code>] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>field</var>]… [<code>-S</code> <var>field</var>]… [<code>-t</code> <var>type</var>[,<var>type</var>]…] <var>filesystem</var>|<var>snapshot</var>|<var>path</var></dt> 
<dd>Displays space consumed by, and quotas on, each user in the specified filesystem, snapshot, or path. If a path is given, the filesystem that contains that path will be used. This corresponds to the <b>userused@</b><i>user</i>, <b>userobjused@</b><i>user</i>, <b>userquota@</b><i>user</i>, and <b>userobjquota@</b><i>user</i> properties. <dl> 
<dt><code>-H</code></dt> 
<dd>Do not print headers, use tab-delimited output.</dd> 
<dt><code>-S</code> <var>field</var></dt> 
<dd>Sort by this field in reverse order. See <code>-s</code>.</dd> 
<dt><code>-i</code></dt> 
<dd>Translate SID to POSIX ID. The POSIX ID may be ephemeral if no mapping exists. Normal POSIX interfaces (like <a href="/docs/linux/man/2-stat/">stat</a>(2), <code>ls</code> <code>-l</code>) perform this translation, so the <code>-i</code> option allows the output from <code>zfs</code> <code>userspace</code> to be compared directly with those utilities. However, <code>-i</code> may lead to confusion if some files were created by an SMB user before a SMB-to-POSIX name mapping was established. In such a case, some files will be owned by the SMB entity and some by the POSIX entity. However, the <code>-i</code> option will report that the POSIX entity has the total usage and quota for both.</dd> 
<dt><code>-n</code></dt> 
<dd>Print numeric ID instead of user/group name.</dd> 
<dt><code>-o</code> <var>field</var>[,<var>field</var>]…</dt> 
<dd>Display only the specified fields from the following set: <b>type</b>, <b>name</b>, <b>used</b>, <b>quota</b>. The default is to display all fields.</dd> 
<dt><code>-p</code></dt> 
<dd>Use exact (parsable) numeric output.</dd> 
<dt><code>-s</code> <var>field</var></dt> 
<dd>Sort output by this field. The <code>-s</code> and <code>-S</code> flags may be specified multiple times to sort first by one field, then by another. The default is <code>-s</code> <b>type</b> <code>-s</code> <b>name</b>.</dd> 
<dt><code>-t</code> <var>type</var>[,<var>type</var>]…</dt> 
<dd>Print only the specified types from the following set: <b>all</b>, <b>posixuser</b>, <b>smbuser</b>, <b>posixgroup</b>, <b>smbgroup</b>. The default is <code>-t</code> <b>posixuser</b>,<b>smbuser</b>. The default can be changed to include group types.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>groupspace</code> [<code>-Hinp</code>] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>field</var>]… [<code>-S</code> <var>field</var>]… [<code>-t</code> <var>type</var>[,<var>type</var>]…] <var>filesystem</var>|<var>snapshot</var></dt> 
<dd>Displays space consumed by, and quotas on, each group in the specified filesystem or snapshot. This subcommand is identical to <code>userspace</code>, except that the default types to display are <code>-t</code> <b>posixgroup</b>,<b>smbgroup</b>.</dd> 
<dt><code>zfs</code> <code>projectspace</code> [<code>-Hp</code>] [<code>-o</code> <var>field</var>[,<var>field</var>]…] [<code>-s</code> <var>field</var>]… [<code>-S</code> <var>field</var>]… <var>filesystem</var>|<var>snapshot</var>|<var>path</var></dt> 
<dd>Displays space consumed by, and quotas on, each project in the specified filesystem or snapshot. This subcommand is identical to <code>userspace</code>, except that the project identifier is a numeral, not a name. So need neither the option <code>-i</code> for SID to POSIX ID nor <code>-n</code> for numeric ID, nor <code>-t</code> for types.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zfsprops(7), zfs-set(8)</p>
