---
title: "rpc_gss_get_mechanisms(3)"
name: "rpc_gss_get_mechanisms"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_gss_get_mechanisms/"
description: "rpc_gss_get_mechanisms – Get installed mechanisms"
---

<p><code>rpc_gss_get_mechanisms</code> – Get installed mechanisms</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpcsec_gss.h&gt;
const char **
rpc_gss_get_mechanisms(void);</code></pre><h2>DESCRIPTION</h2>
<p>Return a <code>NULL</code> terminated list of installed security mechanisms.</p> <h2>AVAILABILITY</h2>
<p>The <code>rpc_gss_get_mechanisms</code>() function is part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-gssapi/">gssapi</a>(3), rpcsec_gss(3)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Doug Rabson ⟨dfr@FreeBSD.org⟩.</p>
