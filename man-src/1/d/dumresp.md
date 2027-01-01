---
title: "dumresp(1)"
name: "dumresp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumresp/"
description: "dumresp – A dumb DNS responder"
---

<p>dumresp – A dumb DNS responder</p> <h2>SYNOPSIS</h2>
<pre><code>dumresp LOCAL-ADDRESS LOCAL-PORT NUMBER-OF-PROCESSES [tcp]</code></pre><h2>DESCRIPTION</h2>
<p><b>dumresp</b> accepts DNS packets on <i>LOCAL-ADDRESS</i>:<i>LOCAL-PORT</i> and simply replies with the same query, with the QR bit set. When <i>NUMBER-OF-PROCESSES</i> is set to anything but 1, <b>dumresp</b> will spawn <i>NUMBER-OF-PROCESSES</i> forks and use the SO_REUSEPORT option to bind to the port.</p> <h2>OPTIONS</h2>
<p>tcp: Whether to listen and accept TCP connections in addition to UDP packets. Defaults to false.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-socket/">socket</a>(7)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
