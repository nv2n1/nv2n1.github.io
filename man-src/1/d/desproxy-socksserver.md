---
title: "desproxy-socksserver(1)"
name: "desproxy-socksserver"
section: "1"
letter: "d"
url: "/docs/linux/man/1-desproxy-socksserver/"
description: "desproxy-socksserver – Using desproxy with dynamic connections"
---

<p>desproxy-socksserver – Using desproxy with dynamic connections</p> <h2>SYNOPSIS</h2>
<pre><code>  desproxy-socksserver proxy_host proxy_port local_port</code></pre><h2>OPTIONS</h2>
<p>None.</p> <h2>DESCRIPTION</h2>
<p>You can see that for every application that needs to be un-proxyzed you have to start a desproxy program. That is OK if you are using irc, ssh or other application that always connects to the same server. But if you need to dynamically establish TCP connections it's impossible to follow that path.</p>
<p>That's why desproxy-socksserver, which is just a desproxy implementation of a Socks 5 Server. A Socks 5 Server is like a &quot;TCP proxy&quot;: you just request a TCP connection and the Socks 5 Server does the work for you. Of course, client applications need to have support for Socks 5 Server.</p> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>FILES</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>dnsproxy</b>(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Jari Aalto &lt;jari.aalto@cante.net&gt;, for the Debian GNU system (but may be used by others). Released under license GPL v2 or any later version.</p>
