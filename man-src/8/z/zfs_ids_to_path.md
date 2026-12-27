---
title: "zfs_ids_to_path(8)"
name: "zfs_ids_to_path"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs_ids_to_path/"
description: "zfs_ids_to_path – convert objset and object ids to names and paths"
---

<p><code>zfs_ids_to_path</code> – convert objset and object ids to names and paths</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs_ids_to_path</code></td> <td>[<code>-v</code>] <var>pool</var> <var>objset-id</var> <var>object-id</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>zfs_ids_to_path</b> utility converts a provided objset and object ids into a path to the file they refer to.</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Verbose. Print the dataset name and the file path within the dataset separately. This will work correctly even if the dataset is not mounted.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zdb(8), zfs(8)</p>
