---
title: "lctl-nodemap-banlist-add(8)"
name: "lctl-nodemap-banlist-add"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-banlist-add/"
description: "lctl-nodemap_banlist_add – define a range of banned NIDs for a nodemap"
---

<p>lctl-nodemap_banlist_add – define a range of banned NIDs for a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_banlist_add</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap banlist_add</code></td> <td>[<b>--name</b> <i>NODEMAP_NAME</i>] <b>--range</b><i> NID_RANGE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_banlist_add</b> adds a range of banned NIDs to an existing nodemap, either a normal or the default nodemap. For normal nodemaps, the banned NID range must be included into a regular NID range associated with the nodemap. For the default nodemap, the added range of banned NIDs must not conflict with any NID range defined on any other nodemap. <br/> If the <b>--name</b> option is omitted, the nodemap to add the banlist to will be inferred from the existing NID ranges that include the provided ban range. If none is found, the default nodemap will be used. <br/> Clients with NIDs that fall into the banned range will be blocked by servers, and will get 'Operation not permitted' for all requests except unmount. The banning happens as soon as the nodemap definition is propagated to the servers. As long as a client is banned, it cannot mount Lustre.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap that this banned NID range should be added to. It may be 'default' and will accept any NID not in another nodemap.</dd> 
<dt><b>--range</b><i> NID_RANGE</i></dt> 
<dd>The banned NID range that should be added to the nodemap. The syntax is the same as the regular NID range, as detailed in <b>lctl-nodemap-add-range</b>(8).</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_banlist_add --name remotesite --range 192.168.1.[1-254]@tcp</b>
<b># lctl nodemap_banlist_add --name othersite --range 192.168.2.[1-254]@tcp</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_banlist_add</b> is part of the <b>lustre</b>(7) filesystem package since release 2.16.56.</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-banlist-del</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
