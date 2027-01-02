---
title: "lctl-nodemap_add_idmap(8)"
name: "lctl-nodemap_add_idmap"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_add_idmap/"
description: "lctl-nodemap_add_idmap – define ID mappings for a nodemap"
---

<p>lctl-nodemap_add_idmap – define ID mappings for a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_add_idmap</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap add_idmap</code></td> <td><b>--name</b> <i>NODEMAP_NAME</i> <b>--idtype</b> {<b>uid</b>|<b>gid</b>|<b>projid</b>} <b>--idmap</b> <i>CLIENTID</i>[-<i>CLIENTID_END</i>]:<i>FSID</i>[-<i>FSID_END</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_add_idmap</b> adds an identity mapping to a nodemap. Clients that are members of the given nodemap will have the identities of their users mapped accordingly.</p>
<p>When offsets are defined on the nodemap, any explicit identity mapping should map to an <i>FSID</i> in the offset range [ 0, offset_limit-1 ], otherwise the mapped ID would escape offsetting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap that this idmap should be added to.</dd> 
<dt><b>--idtype</b> {<b>uid</b>|<b>gid</b>|<b>projid</b>}</dt> 
<dd>Either &quot;uid&quot; or &quot;gid&quot; or &quot;projid&quot; depending on if it is a user ID or group ID or project ID that is to be mapped.</dd> 
<dt><b>--idmap</b><i> CLIENTID[</i><b>-</b><i>CLIENTID_END]</i><b>:</b><i>FSID[</i><b>-</b><i>FSID_END]</i></dt> 
<dd>The identity to map, and what it should be mapped to. The first number is the ID of the user or group as it is on the client, and the second number is the ID that it should map to on the Lustre filesystem.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_add_idmap --name remotesite --idtype uid --idmap 2001:1001</b>
<b># lctl nodemap_add_idmap --name remotesite --idtype gid --idmap 2002:1002</b>
<b># lctl nodemap_add_idmap --name remotesite --idtype projid --idmap 33:1</b>
<b># lctl nodemap_add_idmap --name othersite --idtype uid --idmap 0-999:9000</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_add_idmap</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-offset</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-offset</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
