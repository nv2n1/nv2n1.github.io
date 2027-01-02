---
title: "lctl-nodemap_set_fileset(8)"
name: "lctl-nodemap_set_fileset"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_set_fileset/"
description: "lctl-nodemap_set_fileset – add a fileset to a nodemap"
---

<p>lctl-nodemap_set_fileset – add a fileset to a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>[[deprecated]] lctl nodemap_set_fileset</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>[[deprecated]] lctl nodemap set_fileset</code></td> <td><b>--name</b><i> NODEMAP</i> <b>--fileset</b><i> SUBDIRECTORY</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><i>Note:</i> Since Lustre 2.16.56, this command is deprecated and only affects the primary fileset. It is likely to disappear altogether in a future Lustre release. Adding and deleting filesets should now be handled by <b>lctl nodemap_fileset_{add/del}</b> , respectively.</p>
<p><b>nodemap_set_fileset</b> adds <i>FILESET</i> to the specified <i>NODEMAP</i>. The <i>SUBDIRECTORY</i> must begin with '/'. Clients belonging to <i>NODEMAP</i> will be automatically presented the corresponding <i>SUBDIRECTORY</i> when mounting. This means these clients are doing an implicit subdirectory mount on the subdirectory represented by the defined <i>SUBDIRECTORY</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP</i></dt> 
<dd>The name of the nodemap that this fileset should be associated with.</dd> 
<dt><b>--fileset</b><i> SUBDIRECTORY</i></dt> 
<dd>The fileset to restrict the clients to. The fileset must begin with '/'.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Set and remove a fileset to nodemaps:</p>
<pre><b># lctl nodemap_set_fileset --name tenant1 --fileset '/dir1'</b>
<b># lctl nodemap_set_fileset --name admins --fileset ''</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_set_fileset</b> is part of the <b>lustre</b>(7) filesystem package since release 2.9.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-fileset-add</b>(8), <b>lctl-nodemap-fileset-del</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
