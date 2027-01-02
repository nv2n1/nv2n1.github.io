---
title: "lctl-nodemap_set_cap(8)"
name: "lctl-nodemap_set_cap"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_set_cap/"
description: "lctl-nodemap_set_cap – set user capabilities"
---

<p>lctl-nodemap_set_cap – set user capabilities</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_set_cap</code></td> <td><b>--name</b><i> NODEMAP</i> <b>--caps</b><i> CAPABILITIES</i> <b>--type</b><i> {mask|set|off}</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_set_cap</b> defines capabilities for regular users on the specified <i>NODEMAP</i>, as described by <i>CAPABILITIES</i>. The <i>CAPABILITIES</i> are a mask if the type is <b>mask</b> or a 'set' if type is <b>set</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP</i></dt> 
<dd>The name of the nodemap to define capabilities for.</dd> 
<dt><b>--caps</b><i> CAPABILITIES</i></dt> 
<dd>is the capabilities to apply.</dd> 
<dt><b>--type</b><i> {mask|set|off}</i></dt> 
<dd>is the desired type for capabilities: <b>mask</b> for a capability mask, <b>set</b> to set user capabilities to the specified value, <b>off</b> to disable capabilities filtering.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Define a capability mask as &quot;cap_chown,cap_dac_read_search&quot; on nodemap 'nm1':</p>
<pre><b># lctl nodemap_set_cap --name nm1 --caps cap_chown,cap_dac_read_search --type mask</b>
</pre>
<p>Add &quot;cap_fowner&quot; to the capability mask on nodemap 'nm1':</p>
<pre><b># lctl nodemap_set_cap --name nm1 --caps +cap_fowner --type mask</b>
</pre>
<p>Remove all capabilities users might have on nodemap 'nm1':</p>
<pre><b># lctl nodemap_set_cap --name nm1 --caps 0 --type mask</b>
</pre>
<p>Set capabilities to &quot;cap_linux_immutable,cap_sys_resource&quot; for regular users on nodemap 'nm2':</p>
<pre><b># lctl nodemap_set_cap --name nm2 --caps cap_linux_immutable,cap_sys_resource --type set</b>
</pre>
<p>Add &quot;cap_fsetid&quot; to the capabilities for regular users on nodemap 'nm2':</p>
<pre><b># lctl nodemap_set_cap --name nm2 --caps +cap_fsetid --type set</b>
</pre>
<p>Disable capabilities filtering for regular users on nodemap 'nm2':</p>
<pre><b># lctl nodemap_set_cap --name nm2 --type off</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_set_cap</b> is part of the <b>lustre</b>(7) filesystem package since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
