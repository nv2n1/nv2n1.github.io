---
title: "friskserver(6)"
name: "friskserver"
section: "6"
letter: "f"
url: "/docs/linux/man/6-friskserver/"
description: "friskserver – network risk board-game server"
---

<p>friskserver – network risk board-game server</p> <h2>SYNOPSIS</h2>
<pre><code>friskserver &amp;</code></pre><h2>DESCRIPTION</h2>
<p><b>friskserver</b> is the server that controls a particular game of risk. It will start up on the machine it is run on and wait for clients to connect.</p> <h2>NOTES</h2>
<p>The server (and client) normally use port <b>5324</b>. Changing this will require editing the source (<b>RISK_PORT</b> in <i>riskgame.h</i>) and then recompiling everything to use that port.</p> <h2>SEE ALSO</h2>
<p><b>aiColson</b>(6), <b>aiConway</b>(6), <b>aiDummy</b>(6), <b>risk</b>(6), <b>xfrisk</b>(6)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joseph Nahmias &lt;jello@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
