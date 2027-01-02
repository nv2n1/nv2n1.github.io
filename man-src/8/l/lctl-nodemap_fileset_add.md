---
title: "lctl-nodemap_fileset_add(8)"
name: "lctl-nodemap_fileset_add"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_fileset_add/"
description: "lctl-nodemap_fileset_add – add a fileset to a nodemap"
---

<p>lctl-nodemap_fileset_add – add a fileset to a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_fileset_add</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap fileset_add</code></td> <td>[<b>--alt</b>] [<b>--ro</b>] <b>--name</b><i> NODEMAP_NAME</i> <b>--fileset</b><i> SUBDIRECTORY</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_fileset_add</b> adds a fileset with a <i>SUBDIRECTORY</i> path to a nodemap, specified by its <i>NODEMAP_NAME</i>. The <i>SUBDIRECTORY</i> must begin with a slash ('<b>/</b>') and represents a relative path from the root of the Lustre file system.</p>
<p>Filesets can be used to provide namespace isolation within the Lustre file system by explicitly restricting clients of a nodemap to a specific <b>SUBDIRECTORY</b> when mounting the client. The restriction depends on whether the fileset is designated as primary or alternate (using the <b>--alt</b> option). Further, the fileset can be restricted to be mounted as read-only using the <b>--ro</b> option. Note that the nodemap '<b>readonly_mount</b>' property takes precedence if a fileset is set to read-write which is the fileset default. On mounting the Lustre client the following rules apply:</p>
<dl> 
<dt>1.</dt> 
<dd>If the nodemap is inactive or no filesets are defined, no subdirectory restrictions are applied.</dd> 
<dt>2.</dt> 
<dd>If the primary fileset is set and no subdirectory is presented when mounting the Lustre client, the primary fileset's <b>SUBDIRECTORY</b> is used as the file system root.</dd> 
<dt>3.</dt> 
<dd>If any defined fileset (primary or alternate) matches the presented mounted subdirectory exactly or as a prefix, the subdirectory mount is used as the file system root.</dd> 
<dt>4.</dt> 
<dd>If fileset matches in 3, the presented mounting subdirectory is appended to the primary fileset. Note, if the resulting subdirectory is matched by any other (alternate) fileset that has the read-only flag set, read-only is enforced for this mounting subdirectory.</dd>
</dl>
<p>If no primary fileset is set, only 3 applies.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--name</b> NODEMAP_NAME</dt> 
<dd>The name of the nodemap that this fileset should be associated with.</dd> 
<dt><b>-f</b>, <b>--fileset</b> SUBDIRECTORY</dt> 
<dd>The fileset to restrict the clients to. The fileset must begin with '/'.</dd> 
<dt><b>-a</b>, <b>--alt</b></dt> 
<dd>Indicates that this fileset should be added as an alternate fileset. Without this option, the fileset is added as the primary fileset. A nodemap is restricted to a single primary fileset while up to 255 alternate filesets can be added per nodemap. Duplicate fileset definitions across fileset types are not allowed.</dd> 
<dt><b>-r</b>, <b>--ro</b></dt> 
<dd>Indicates that the fileset should be mounted as read-only (defaults to read-write if not set).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Add a primary fileset to nodemap 'tenant1':</p>
<pre><b># lctl nodemap_fileset_add --name tenant1 --fileset '/dir0'</b>
<b># lctl nodemap_fileset_add --name tenant1 --fileset '/dir1' --ro</b>
</pre>
<p>Add alternate filesets to different nodemaps:</p>
<pre><b># lctl nodemap_fileset_add --name tenant1 --fileset '/dir2' --alt</b>
<b># lctl nodemap_fileset_add --name tenant1 --fileset '/dir3' --alt</b>
<b># lctl nodemap_fileset_add --name tenant2 --fileset '/dir10' --alt</b>
<b># lctl nodemap_fileset_add --name tenant2 --fileset '/dir11' --alt --ro</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_fileset_add</b> is part of the <b>lustre</b>(7) filesystem package since release 2.17.0.</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-fileset-del</b>(8), <b>lctl-nodemap-fileset-modify</b>(8), <b>lctl-nodemap-new</b>(8),</p>
