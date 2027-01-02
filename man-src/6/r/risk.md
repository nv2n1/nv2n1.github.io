---
title: "risk(6)"
name: "risk"
section: "6"
letter: "r"
url: "/docs/linux/man/6-risk/"
description: "risk – start up a single-player version of risk"
---

<p>risk – start up a single-player version of risk</p> <h2>SYNOPSIS</h2>
<pre><code>risk [server]</code></pre><h2>DESCRIPTION</h2>
<p><b>risk</b> is a script that sets up everything needed for a single-client game of risk. By default, it will start the risk server on the local machine, connect all available computer players to the server and start up the xfrisk client and connect to the server. If a server is specified, the server will not be started, and the computer players and client will try to connect to the machine requested.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>server</b></dt> 
<dd>Name of the machine running the friskserver to connect with.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>aiColson</b>(6), <b>aiConway</b>(6), <b>aiDummy</b>(6), <b>friskserver</b>(6), <b>xfrisk</b>(6)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joseph Nahmias &lt;jello@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
