---
title: "lctl-nodemap-del(8)"
name: "lctl-nodemap-del"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-del/"
description: "lctl-nodemap_del – delete an existing nodemap"
---

<p>lctl-nodemap_del – delete an existing nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_del</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap del</code></td> <td><b>--name</b><i> NODEMAP_NAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_del</b> deletes an existing nodemap. All of the associated mappings and NID ranges will be removed as well, and existing clients will be moved to the default nodemap.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap to delete. The default nodemap cannot be deleted.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_del --name remotesite</b>
<b># lctl nodemap_del --name othersite</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_del</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
