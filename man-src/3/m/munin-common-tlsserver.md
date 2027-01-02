---
title: "Munin::Common::TLSServer(3)"
name: "munin-common-tlsserver"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-common-tlsserver/"
description: "Munin::Node::TLSServer – Implements the server side of the STARTTLS protocol"
---

<p>Munin::Node::TLSServer – Implements the server side of the STARTTLS protocol</p> <h2>SYNOPSIS</h2>
<pre><code> # After receiving a STARTTLS request:
 $tls = Munin::Node::TLSServer-&gt;new(...);
 $tls-&gt;start_tls();</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre> $tls = Munin::Node::TLSServer-&gt;new(...);
    </pre> <p>See Munin::Node::TLS for documentation for constructor arguments.</p> </dd> 
<dt><b>start_tls</b></dt> 
<dd> <pre> $tls-&gt;start_tls();
    </pre> <p>Process a STARTTLS request</p> </dd>
</dl>
