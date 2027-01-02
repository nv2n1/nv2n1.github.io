---
title: "lctl-nodemap-del-range(8)"
name: "lctl-nodemap-del-range"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-del-range/"
description: "lctl-nodemap_del_range – delete an existing NID range from a nodemap"
---

<p>lctl-nodemap_del_range – delete an existing NID range from a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_del_range</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap del_range</code></td> <td><b>--name</b><i> NODEMAP_NAME</i> <b>--range</b><i> NID_RANGE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_del_range</b> deletes a NID range from a nodemap. Clients will be moved to the default nodemap.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap that this range should be deleted from.</dd> 
<dt><b>--range</b><i> NID_RANGE</i></dt> 
<dd>The NID range that should be deleted from the nodemap.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_del_range --name remotesite --range 192.168.1.[1-254]@tcp</b>
<b># lctl nodemap_del_range --name secondremotesite --range 192.168.2.[1-254]@tcp</b>
<b># lctl nodemap_del_range --name thirdremotesite --range 2001:0db8::/32@tcp</b>
<b># lctl nodemap_del_range --name fourthremotesite --range [1-60000]@kfi</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_del_range</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
