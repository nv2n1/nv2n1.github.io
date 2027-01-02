---
title: "x2gobroker-daemon-debug(8)"
name: "x2gobroker-daemon-debug"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gobroker-daemon-debug/"
description: "x2gobroker-daemon-debug – Debug X2Go Session Broker's Standalone Daemon"
---

<p>x2gobroker-daemon-debug – Debug X2Go Session Broker's Standalone Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>x2gobroker-daemon-debug
[ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gobroker-daemon-debug</b> is a helper tool for the site admin that launches the standalone http(s) daemon of X2Go Session Broker in debug and interactive mode. Debug mode is activated automatically, all logging is re-directed to STDERR (instead of logging into the broker's log files).</p>
<p>The <b>x2gobroker-daemon-debug</b> scripts accepts all options of <b>x2gobroker</b> except the <i>--mode</i> option (which is enforced by <b>x2gobroker-daemon-debug</b> by default).</p>
<p><b>x2gobroker-daemon-debug</b> requires root privileges.</p> <h2>SEE ALSO</h2>
<p>x2gobroker(1)</p> <h2>AUTHOR</h2>
<p>This manual has been written for the X2Go project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
