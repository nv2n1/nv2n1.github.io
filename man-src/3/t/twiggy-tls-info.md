---
title: "Twiggy::TLS::Info(3)"
name: "twiggy-tls-info"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twiggy-tls-info/"
description: "Twiggy::TLS::Info – TLS connection information"
---

<p>Twiggy::TLS::Info – TLS connection information</p> <h2>SYNOPSIS</h2>
<p>In PSGI application:</p><pre><code>    warn "Client's CommonName: " . $env-&gt;{"psgi.tls"}-&gt;client_certificate('cn');
    warn "Used cipher: " . $env-&gt;{"psgi.tls"}-&gt;cipher;</code></pre><h2>METHODS</h2> <h3>client_certificate</h3>
<p>Retrieve value from client certificate. If no field is given the internal representation of certificate from Net::SSLeay is returned. The list of fields can be found in IO::Socket::SSL &quot;peer_certificate&quot; method documentation.</p> <h3>cipher</h3>
<p>Returns the string form of the cipher used for current connection.</p>
