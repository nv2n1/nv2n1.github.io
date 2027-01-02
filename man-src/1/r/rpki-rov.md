---
title: "rpki-rov(1)"
name: "rpki-rov"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpki-rov/"
description: "rpki-rov – rpki route origin validator"
---

<p>rpki-rov – rpki route origin validator</p> <h2>SYNOPSIS</h2>
<pre><code>rpki-rov HOST PORT</code></pre><h2>DESCRIPTION</h2>
<p><b>rpki-rov</b> is a command line interface that implements RPKI route origin validation. It connects to the rpki server described by <i>host</i> and <i>port</i> and can be used interactively or via pipes. The format of the input parameter is always &quot;<i>IP PREFIXLENGTH ASN</i>&quot; followed by a newline.</p> <h2>EXAMPLES</h2>
<p>Pipe into stdin</p>
 <pre>echo &quot;93.175.146.0 24 12654&quot; | rpki-rov rpki.example.com 8282</pre>  <h2>BUGS</h2>
<p>Does currently not support ssh-based rpki server.</p>
