---

title: "cockpit-bridge(1)"
name: "cockpit-bridge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cockpit-bridge/"
description: "cockpit-bridge – Cockpit Host Bridge"
---

<p>cockpit-bridge – Cockpit Host Bridge</p> <h2>SYNOPSIS</h2>
<pre><code>cockpit-bridge [--help] [--packages]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cockpit-bridge</b> program is used by Cockpit to relay messages and commands from the Web front end to the server. Among other things it relays DBus, and spawns processes on behalf of the Web user interface.</p>
<p>This program is not routinely run by users or administrators. It is in the <b>$PATH</b> so that Cockpit can find it when connecting between hosts. However there are some diagnostics available when running from the command line.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show help options.</p>
<p><b>--interact</b>=<i>boundary</i></p>
<p>Interact with the raw cockpit1 protocol. Useful for debugging and testing. Specify a <i>boundary</i> which should be on an empty line between messages.</p>
<p><b>--packages</b></p>
<p>List all available Cockpit packages and exit. Note this includes packages available to the user running this command.</p>
<p><b>--version</b></p>
<p>Show Cockpit version information.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the <i>upstream bug tracker</i> &lt;https://github.com/cockpit-project/cockpit/issues/new&gt;.</p> <h2>AUTHOR</h2>
<p>Cockpit has been written by many <i>contributors</i> &lt;https://github.com/cockpit-project/cockpit&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cockpit-ws/">cockpit-ws</a></b>(8)</p>
