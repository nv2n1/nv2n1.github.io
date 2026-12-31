---
title: "umad_get_ca_portguids(3)"
name: "umad_get_ca_portguids"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_get_ca_portguids/"
description: "umad_get_ca_portguids – get the InfiniBand device ports GUIDs"
---

<p>umad_get_ca_portguids – get the InfiniBand device ports GUIDs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_get_ca_portguids(char *ca_name, __be64 *portguids, int max);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_get_ca_portguids()</b> fills the <i>portguids</i> array with up to <i>max</i> port GUIDs belonging the specified IB device <i>ca_name</i> , or to the default IB device if <i>ca_name</i> is NULL. The argument <i>portguids</i> is an array of <i>max</i> uint64_t entries.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>umad_get_ca_portguids()</b> returns a non-negative value equal to the number of port GUIDs actually filled. Not all filled entries may be valid. Invalid entries will be 0. For example, on a CA node with only one port, this function returns a value of 2. In this case, the value at index 0 will be invalid as it is reserved for switches. On failure, a negative value is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_get_cas_names/">umad_get_cas_names</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 
 
<dt>Dotan Barak &lt;dotanb@mellanox.co.il&gt;</dt> 

</dl>
