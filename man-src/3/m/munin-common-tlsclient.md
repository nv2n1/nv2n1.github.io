---
title: "Munin::Common::TLSClient(3)"
name: "munin-common-tlsclient"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-common-tlsclient/"
description: "Munin::Node::TLSClient – Implements the client side of the STARTTLS protocol"
---

<p>Munin::Node::TLSClient – Implements the client side of the STARTTLS protocol</p> <h2>SYNOPSIS</h2>
<pre><code> $tls = Munin::Node::TLSClient-&gt;new(...);
 $tls-&gt;start_tls();</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre> $tls = Munin::Node::TLSClient-&gt;new(...);
    </pre> <p>See Munin::Node::TLS for documentation for constructor arguments.</p> </dd> 
<dt><b>start_tls</b></dt> 
<dd> <pre> $tls-&gt;start_tls();
    </pre> <p>Begin a STARTTLS request</p> </dd>
</dl>
