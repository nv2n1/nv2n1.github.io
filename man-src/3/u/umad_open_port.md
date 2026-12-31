---
title: "umad_open_port(3)"
name: "umad_open_port"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_open_port/"
description: "umad_open_port – open InfiniBand device port for umad access"
---

<p>umad_open_port – open InfiniBand device port for umad access</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_open_port(char *ca_name, int portnum);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_open_port()</b> opens the port <i>portnum</i> of the IB device <i>ca_name</i> for umad access. The port is selected by the library if not all parameters are provided (see <b>umad_get_port()</b> for details). <br/>
</p> <h2>RETURN VALUE</h2>
<p><b>umad_open_port()</b> returns 0 or an unique positive value of umad device descriptor on success, and a negative value on error as follows: <br/> -EOPNOTSUPP ABI version doesn't match <br/> -ENODEV IB device can't be resolved <br/> -EINVAL port is not valid (bad <i>portnum</i> or no umad device) <br/> -EIO umad device for this port can't be opened</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_close_port/">umad_close_port</a></b>(3), <b><a href="/docs/linux/man/3-umad_get_cas_names/">umad_get_cas_names</a></b>(3), <b><a href="/docs/linux/man/3-umad_get_port/">umad_get_port</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
