---
title: "umad_register(3)"
name: "umad_register"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_register/"
description: "umad_register – register the specified management class and version for port"
---

<p>umad_register – register the specified management class and version for port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_register(int portid, int mgmt_class, int mgmt_version , uint8_t rmpp_version, long method_mask[16/sizeof(long)]);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_register()</b> registers the specified management class, management version, and whether RMPP is being used for the port specified by the <i>portid</i> parameter. If <i>method_mask</i> array is provided, the caller is registered as a replier (server) for the methods having their corresponding bit on in the <i>method_mask.</i> If <i>method_mask</i> is NULL, the caller is registered as a MAD client, meaning that it can only receive replies on MADs that it sent (solicited MADs).</p> <h2>RETURN VALUE</h2>
<p><b>umad_register()</b> returns non-negative agent id number on success, and a negative value on error as follows: <br/> -EINVAL invalid port handle <br/> -EPERM registration failed</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_register_oui/">umad_register_oui</a>(3),</b> <b><a href="/docs/linux/man/3-umad_unregister/">umad_unregister</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
