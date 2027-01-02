---
title: "lctl-nodemap_del_offset(8)"
name: "lctl-nodemap_del_offset"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_del_offset/"
description: "lctl-nodemap_del_offset – remove ID mapping offset from a nodemap"
---

<p>lctl-nodemap_del_offset – remove ID mapping offset from a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_del_offset</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap del_offset</code></td> <td><b>--name</b><i> NAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_del_offset</b> removes an identity mapping offset from a nodemap for the UID, GID and PROJID types.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NAME</i></dt> 
<dd>The name of the nodemap to remove the offset from.</dd>
</dl> <h2>NOTES</h2>
<p>Removing an offset from a nodemap does <b>not</b> affect the UID, GID, or PROJID of any files that were previously created under this nodemap. If these files are mapped into a different nodemap, then their UID, GID, and PROJID must be changed on a trusted client with access to the unmapped, canonical file system IDs using <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1), and <b>lfs project</b>(1) from the old offset range to the new offset. As such, removing an offset from a nodemap should be avoided whenever possible.</p> <h2>EXAMPLES</h2>
<p>Remove the already existing offset from nodemap remotesite:</p> <pre><b># lctl nodemap_del_offset --name remotesite</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_del_offset</b> is part of the <b>lustre</b>(7) filesystem package since release 2.16.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-offset</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8), <b>lctl-nodemap-new</b>(8)</p>
