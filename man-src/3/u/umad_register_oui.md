---
title: "umad_register_oui(3)"
name: "umad_register_oui"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_register_oui/"
description: "umad_register_oui – register the specified class in vendor range 2 for port"
---

<p>umad_register_oui – register the specified class in vendor range 2 for port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_register_oui(int portid, int mgmt_class, uint8_t rmpp_version, uint8_t oui[3], uint32_t method_mask[4]);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_register_oui()</b> registers the specified class in vendor range 2, the specified <i>oui,</i> and whether RMPP is being used for the port specified by the <i>portid</i> handle. If <i>method_mask</i> array is provided, the caller is registered as a replier (server) for the methods having their corresponding bit on in the <i>method_mask.</i> If <i>method_mask</i> is NULL, the caller is registered as a MAD client, meaning that it can only receive replies on MADs that it sent (solicited MADs).</p> <h2>RETURN VALUE</h2>
<p><b>umad_register()</b> returns non-negative agent id number on success, and a negative value on error as follows: <br/> -EINVAL invalid port handle or class is not in the vendor class 2 range <br/> -EPERM registration failed</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_register/">umad_register</a></b>(3), <b><a href="/docs/linux/man/3-umad_unregister/">umad_unregister</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
