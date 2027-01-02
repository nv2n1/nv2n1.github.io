---
title: "lctl-nodemap-banlist-del(8)"
name: "lctl-nodemap-banlist-del"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-banlist-del/"
description: "lctl-nodemap_banlist_del – delete an existing banned NID range from a nodemap"
---

<p>lctl-nodemap_banlist_del – delete an existing banned NID range from a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_banlist_del</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap banlist_del</code></td> <td>[<b>--name</b> <i>NODEMAP_NAME</i>] <b>--range</b><i> NID_RANGE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_banlist_del</b> deletes a banned NID range from a nodemap. If the <b>--name</b> option is omitted, the nodemap to delete the banlist from will be inferred from the existing NID ranges that include the provided ban range. If none is found, the default nodemap will be used. <br/> Clients part of the removed banlist will be able to resume normal operations, reconnect to the servers, and will be considered part of this nodemap.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap that this banned NID range should be deleted from.</dd> 
<dt><b>--range</b><i> NID_RANGE</i></dt> 
<dd>The banned NID range that should be deleted from the nodemap.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_banlist_del --name remotesite --range 192.168.1.[1-254]@tcp</b>
<b># lctl nodemap_banlist_del --name othersite --range 192.168.2.[1-254]@tcp</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_banlist_del</b> is part of the <b>lustre</b>(7) filesystem package since release 2.16.56.</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-banlist-add</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
