---
title: "lctl-nodemap-fileset-modify(8)"
name: "lctl-nodemap-fileset-modify"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-fileset-modify/"
description: "lctl-nodemap_fileset_modify – modifies an existing fileset of a nodemap"
---

<p>lctl-nodemap_fileset_modify – modifies an existing fileset of a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_fileset_modify</code></td> <td><b>--name</b><i> NODEMAP_NAME</i> <b>--fileset</b><i> SUBDIRECTORY</i> [<b>--rename</b>|<b>-r</b> <i>NEW_SUBDIRECTORY</i>] [<b>--primary</b>|<b>-p</b>] [<b>--alt</b>|<b>-a</b>] [<b>--rw</b>] [<b>--ro</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_fileset_modify</b> modifies the properties of an existing fileset within a nodemap. The fileset is identified by its <i>SUBDIRECTORY</i> path within the nodemap specified by its <i>NODEMAP_NAME</i>. Modifying a fileset can target the fileset's path, its type (primary or alternate), and its access permissions (read-write or read-only). This command cannot move filesets between nodemaps. The <b>--name</b> and <b>--fileset</b> options are mandatory.</p>
<p><b>nodemap_fileset_modify</b> can be used with dynamic nodemaps. However, filesets in dynamic nodemaps cannot be modified to escape the namespace restrictions imposed by any fileset set on the parent's nodemap. Further, read-only filesets on the parent nodemap cannot become read-write on the child nodemap. If the parent nodemap has no fileset defined, the child nodemap can freely modify any fileset.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--name</b> NODEMAP_NAME</dt> 
<dd>Specifies the nodemap containing the fileset to modify.</dd> 
<dt><b>-f</b>, <b>--fileset</b> SUBDIRECTORY</dt> 
<dd>Specifies the path of the fileset to modify.</dd> 
<dt><b>-r</b>, <b>--rename</b> NEW_SUBDIRECTORY</dt> 
<dd>Changes the fileset's path to the specified new subdirectory. The new path must begin with a slash ('<b>/</b>') and cannot yet exist as a fileset of that type on the same nodemap.</dd> 
<dt><b>-p</b>, <b>--primary</b></dt> 
<dd>Converts the fileset to a primary fileset. The flag has no effect if the fileset is already primary. Note that <b>--primary</b> can only convert an alternate fileset to primary if there is currently no primary fileset set on the nodemap. This flag is mutually exclusive with <b>--alt</b> option.</dd> 
<dt><b>-a</b>, <b>--alt</b></dt> 
<dd>Converts the fileset to an alternate fileset. The flag has no effect if the fileset is already alternate. This flag is mutually exclusive with <b>--primary</b> option.</dd> 
<dt><b>--rw</b></dt> 
<dd>Sets the fileset to read-write access mode. The flag has no effect if the fileset is already set to read-write. This flag is mutually exclusive with <b>--ro</b> option.</dd> 
<dt><b>--ro</b></dt> 
<dd>Sets the fileset to read-only access mode which is enforced when the fileset applies for a given <i>SUBDIRECTORY</i> at mount time. The flag has no effect if the fileset is already set to read-only. This flag is mutually exclusive with <b>--rw</b> option.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Rename a fileset. A fileset is unique, therefore the name suffices:</p>
<pre><b># lctl nodemap_fileset_modify --name tenant1 --fileset '/dir1' --rename '/dir2'</b>
</pre>
<p>Convert a primary fileset into an alternate fileset and vice versa:</p>
<pre><b># lctl nodemap_fileset_modify --name tenant1 --fileset '/dir1' --alt</b>
<b># lctl nodemap_fileset_modify --name tenant1 --fileset '/dir1' --primary</b>
</pre>
<p>Change the access mode of a fileset to read-only and back to read-write:</p>
<pre><b># lctl nodemap_fileset_modify --name tenant1 --fileset '/dir1' --ro</b>
<b># lctl nodemap_fileset_modify --name tenant1 --fileset '/dir1' --rw</b>
</pre>
<p>Combine all options to change a fileset's path, type, and access mode. Rename a primary fileset '/dir1' to '/dir2', convert it to an alternate fileset, and set it to read-only:</p>
<pre><b># lctl nodemap_fileset_modify --name tenant1 --fileset '/dir1' --rename '/dir2' --alt --ro</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_fileset_modify</b> is part of the <b>lustre</b>(7) filesystem package since release 2.17.0.</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-fileset-add</b>(8), <b>lctl-nodemap-fileset-del</b>(8) <b>lctl-nodemap-new</b>(8),</p>
