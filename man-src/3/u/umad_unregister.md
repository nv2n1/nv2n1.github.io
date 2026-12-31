---
title: "umad_unregister(3)"
name: "umad_unregister"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_unregister/"
description: "umad_unregister – unregister umad agent"
---

<p>umad_unregister – unregister umad agent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_unregister(int portid, int agentid);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_unregister()</b> unregisters the specified <i>agentid</i> previously registered using <b>umad_register()</b> or <b>umad_register_oui().</b></p> <h2>RETURN VALUE</h2>
<p><b>umad_unregister()</b> returns 0 on success and negative value on error as follows: <br/> -EINVAL invalid port handle or agentid <br/> * (kernel error codes)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_register/">umad_register</a></b>(3), <b><a href="/docs/linux/man/3-umad_register_oui/">umad_register_oui</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
