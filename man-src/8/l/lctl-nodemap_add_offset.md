---
title: "lctl-nodemap_add_offset(8)"
name: "lctl-nodemap_add_offset"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_add_offset/"
description: "lctl-nodemap_add_offset – define ID mapping offset for a nodemap"
---

<p>lctl-nodemap_add_offset – define ID mapping offset for a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_add_offset</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap add_offset</code></td> <td><b>--name</b><i> NAME</i> <b>--offset</b><i> OFFSET</i> <b>--limit</b><i> FSID_COUNT</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_add_offset</b> adds an identity mapping offset to a nodemap for the UID, GID and PROJID types. This command allows admins to create offset ranges for client systems to avoid overlapping assignments in multi-tenant systems. The <i>FSID_COUNT</i> is used to specify the number of IDs mapped by the range, starting with the <b>root</b>(0) user/group/project ID and extending through <i>FSID_COUNT-1</i>.</p>
<p>An offset range cannot overlap into another's offset range.</p>
<p>A nodemap can only have one offset defined. To modify the offset already defined, just assign a new value. Any existing files will <b>not</b> automatically be remapped to the new <i>OFFSET</i> range. IDs must be manually changed on all files for that nodemap with <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1) and <b><a href="/docs/linux/man/1-lfs-project/">lfs-project</a></b>(1) on a trusted client that has access to the unmapped, canonical file system IDs. So modifying a nodemap offset should be avoided if possible.</p>
<p>Once an offset is set on a nodemap, please make sure the explicit mappings are defined so that they do not escape the offset range. This means an explicit mapping should not map a client id to a file system id greater than <i>FSID_COUNT-1</i>. Similarly, the <b>squash_uid</b>, <b>squash_gid</b> and <b>squash_projid</b> values should not be set to a value greater than <i>FSID_COUNT-1</i>. Otherwise this would produce file system IDs outside of the offset range. Finally, the offset limit <i>FSID_COUNT</i> should be defined so that the <b>nobody</b> user (65534) is included in the offset range.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NAME</i></dt> 
<dd>The name of the nodemap that the offset will be applied to.</dd> 
<dt><b>--offset</b><i> OFFSET</i></dt> 
<dd>The given start value for the offset.</dd> 
<dt><b>--limit</b><i> FSID_COUNT</i></dt> 
<dd>The number of IDs in the offset range.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Map the client UID, GID, and PROJID values from the range 0-99999 to the filesystem UID, GID, and PROJID values to the range 100000-199999:</p> <pre><b># lctl nodemap_add_offset --name remotesite --offset 100000 --limit 100000</b>
</pre> <p>This map the &quot;-2&quot; user ID used by some systems for the <b>nobody</b> user to the user ID 65534, which will then be offset by OFFSET to a final UID of 165534 in this example:</p> <pre><b># lctl nodemap_add_idmap --name remotesite --idtype uid --idmap 4294967294:65534</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_add_offset</b> is part of the <b>lustre</b>(7) filesystem package since release 2.16.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-offset</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8), <b>lctl-nodemap-new</b>(8)</p>
