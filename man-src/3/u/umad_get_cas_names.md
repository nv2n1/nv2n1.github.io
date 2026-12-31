---
title: "umad_get_cas_names(3)"
name: "umad_get_cas_names"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_get_cas_names/"
description: "umad_get_cas_names – get list of available InfiniBand device names"
---

<p>umad_get_cas_names – get list of available InfiniBand device names</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_get_cas_names(char cas[][UMAD_CA_NAME_LEN], int max);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_get_cas_names()</b> fills the <i>cas</i> array with up to <i>max</i> local IB devices (CAs) names. The argument <i>cas</i> is a character array with <i>max</i> entries, each with <b>UMAD_CA_NAME_LEN</b> characters.</p> <h2>RETURN VALUE</h2>
<p><b>umad_get_cas_names()</b> returns a non-negative value equal to the number of entries filled, or -1 on errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_get_ca_portguids/">umad_get_ca_portguids</a></b>(3), <b><a href="/docs/linux/man/3-umad_open_port/">umad_open_port</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 
 
<dt>Dotan Barak &lt;dotanb@mellanox.co.il&gt;</dt> 

</dl>
