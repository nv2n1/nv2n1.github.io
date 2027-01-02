---
title: "x2golistsessions_root(8)"
name: "x2golistsessions_root"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2golistsessions_root/"
description: "x2golistsessions_root – List X2Go Sessions for System"
---

<p>x2golistsessions_root – List X2Go Sessions for System</p> <h2>SYNOPSIS</h2>
<pre><code>x2golistsessions_root [&lt;server_hostname&gt;|--all-servers]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2golistsessions_root</b> shows a list of all available X2Go sessions on the server <i>&lt;server_hostname&gt;</i>. If no server hostname is given at the command line, the session list query runs for the local system. If the option <i>--all-servers</i> is given, all X2Go Servers (on a terminal server farm) are queried and sessions from all servers get listed.</p>
<p><b>x2golistsessions_root</b> must be run with root privileges.</p> <h2>RETURN VALUES</h2>
<p>Same as explained in x2golistsessions(1).</p> <h2>SEE ALSO</h2>
<p>x2golistsessions(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
