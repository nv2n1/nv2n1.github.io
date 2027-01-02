---
title: "lctl-nodemap-fileset-del(8)"
name: "lctl-nodemap-fileset-del"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-fileset-del/"
description: "lctl-nodemap_fileset_del – delete filesets from a nodemap"
---

<p>lctl-nodemap_fileset_del – delete filesets from a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_fileset_del</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap fileset_del</code></td> <td><b>--name</b><i> NODEMAP_NAME</i> [<b>--all</b>] [<b>--fileset</b> <i>SUBDIRECTORY</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_fileset_del</b> deletes all filesets or a specific fileset by its <i>SUBDIRECTORY</i> path from a nodemap, specified by its <i>NODEMAP_NAME</i>. The <i>SUBDIRECTORY</i> represents a relative path from the root of the Lustre file system. This operation can delete both primary and alternate filesets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--name</b> NODEMAP_NAME</dt> 
<dd>The name of the nodemap that one or all fileset should be deleted from.</dd> 
<dt><b>-f</b>, <b>--fileset</b> SUBDIRECTORY</dt> 
<dd>The fileset to be deleted specified by its path.</dd> 
<dt><b>--all</b></dt> 
<dd>Indicates that all filesets should be deleted for a given nodemap. Alternatively, <b>--fileset '*'</b> can be used instead for the same effect. This option is mutually exclusive with <b>--fileset</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Delete two different filesets from two different nodemaps:</p>
<pre><b># lctl nodemap_fileset_del --name tenant1 --fileset '/dir1'</b>
<b># lctl nodemap_fileset_del --name tenant2 --fileset '/dir2'</b>
</pre>
<p>Delete all filesets from a given nodemap:</p>
<pre><b># lctl nodemap_fileset_del --name tenant1 --all</b>
<b># lctl nodemap_fileset_del --name tenant2 --fileset '*'</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_fileset_del</b> is part of the <b>lustre</b>(7) filesystem package since release 2.17.0.</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-fileset-add</b>(8), <b>lctl-nodemap-fileset-modify</b>(8), <b>lctl-nodemap-new</b>(8),</p>
