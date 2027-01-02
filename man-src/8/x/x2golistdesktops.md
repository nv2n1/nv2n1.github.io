---
title: "x2golistdesktops(8)"
name: "x2golistdesktops"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2golistdesktops/"
description: "x2golistdesktops – List Available X Desktops"
---

<p>x2golistdesktops – List Available X Desktops</p> <h2>SYNOPSIS</h2>
<pre><code>x2golistdesktops [&lt;server_hostname&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2golistdesktops</b> returns a list of active desktop sessions running on server <i>&lt;server_hostname&gt;</i>. If no server hostname is given at the command line, the fully qualified domain name of the local system is used here.</p>
<p><b>x2golistdesktops</b> is run with X2Go user privileges and it is used by X2Go clients to render a list of available desktops that may be candidates for X2Go desktop sharing (shadow sessions).</p>
<p>The list of desktops will include local desktop sessions (launched via KDM, GDM, etc.) run by the same user, X2Go desktop sessions run by the same user and desktop sessions of other users (local or remote) that are announced via the <b>x2godesktopsharing</b> utility.</p> <h2>RETURN VALUES</h2>
<p>A list of available X desktops, line-by-line.</p>
<p>As exitcode <b>x2golistdesktop</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2godesktopsharing(1)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
