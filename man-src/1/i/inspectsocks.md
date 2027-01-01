---
title: "inspectsocks(1)"
name: "inspectsocks"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inspectsocks/"
description: "inspectsocks – This utility can be used to determine the protocol level of a SOCKS server."
---

<p><b>inspectsocks</b> - This utility can be used to determine the protocol level of a SOCKS server.</p> <h2>SYNOPSIS</h2>
<pre><code>inspectsocks server [port]</code></pre><h2>DESCRIPTION</h2>
<p><b>inspectsocks</b> can be used to determine the SOCKS version that a server supports. Inspectsocks takes as its arguments the ip address/hostname of the SOCKS server and optionally the port number for socks. It then inspects that server to attempt to determine the version that server supports. <br/> Example: <br/> &quot;inspectsocks socks.nec.com 1080&quot; -- attempts to determine the version that the server supports</p> <h2>SEE ALSO</h2>
<p>tsocks.conf(5) <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8)</p> <h2>AUTHOR</h2>
<p>This manpage was created by gustavo panizzo &lt;gfa@zumbi.com.ar&gt; for the Debian package of tsocks. It may be used by others.</p>
