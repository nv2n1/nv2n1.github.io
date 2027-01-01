---
title: "lxqt-policykit-agent(1)"
name: "lxqt-policykit-agent"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxqt-policykit-agent/"
description: "lxqt-policykit-agent – Polkit agent for the LXQt desktop environment"
---

<p>lxqt-policykit-agent – Polkit agent for the <b>LXQt</b> desktop environment</p> <h2>SYNOPSIS</h2>
<pre><code>lxqt-policykit-agent</code></pre><h2>DESCRIPTION</h2>
<p>This module manages PolicyKit for <b>LXQt</b>. The authentication agent ensures that the session user verifies their identity by authenticating either as themselves or as an administrator.</p>
<p>The <b>LXQt modules</b> are desktop independent tools and operate as daemons for the local user for desktop specific operations.</p> <h2>BEHAVIOR</h2>
<p>The module detects privilege escalation on shared resources and presents a security dialog requesting the user's password to proceed with the action.</p> <h2>AUTOSTART</h2>
<p>The module is only shown in <b>LXQt</b> desktop, but it's possible to create an autostart action in other desktop environments.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/lxqt/lxqt-pòlicykit/issues</p> <h2>SEE ALSO</h2>
<p><b>lxqt-session.1</b></p>
<p><b>lxqt-config-session.1</b></p>
<p><b>lxqt-sudo</b></p>
