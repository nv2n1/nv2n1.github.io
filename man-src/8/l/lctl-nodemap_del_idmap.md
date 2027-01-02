---
title: "lctl-nodemap_del_idmap(8)"
name: "lctl-nodemap_del_idmap"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_del_idmap/"
description: "lctl-nodemap_del_idmap – delete an existing idmap from a nodemap"
---

<p>lctl-nodemap_del_idmap – delete an existing idmap from a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_del_idmap</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap del_idmap</code></td> <td><b>--name</b><i> NODEMAP_NAME</i> <b>--idtype</b> {<b>uid</b>|<b>gid</b>|<b>projid</b>} <b>--idmap</b> <i>CLIENTID</i>[-<i>CLIENTID_END</i>]:<i>FSID</i>[-<i>FSID_END</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_del_idmap</b> deletes an idmap from a nodemap. Users or groups or projects in the nodemap with that ID will be squashed, if the trusted flag is not enabled.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap that this idmap should be deleted from.</dd> 
<dt><b>--idtype</b> {<b>uid</b>|<b>gid</b>|<b>projid</b>}</dt> 
<dd>Either &quot;uid&quot; or &quot;gid&quot; or &quot;projid&quot; depending on if it is a user or group or project ID mapping that is to be removed.</dd> 
<dt><b>--idmap</b><i> CLIENTID[</i><b>-</b><i>CLIENTID_END]</i><b>:</b><i>FSID[</i><b>-</b><i>FSID_END]</i></dt> 
<dd>The identity map to delete.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_del_idmap --name remotesite --idtype uid --idmap 2001:1001</b>
<b># lctl nodemap_del_idmap --name remotesite --idtype gid --idmap 2002:1002</b>
<b># lctl nodemap_del_idmap --name remotesite --idtype projid --idmap 33:1</b>
<b># lctl nodemap_add_idmap --name othersite --idtype uid --idmap 0-999:9000</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_del_idmap</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
