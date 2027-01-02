---
title: "mini-buildd-bootstrap-apt(1)"
name: "mini-buildd-bootstrap-apt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mini-buildd-bootstrap-apt/"
description: "mini-buildd-bootstrap-apt – Automated TOFU-style archive keyring package installation from any mini-buildd endpoint."
---

<p>mini-buildd-bootstrap-apt – Automated TOFU-style archive keyring package installation from any mini-buildd endpoint.</p> <h2>SYNOPSIS</h2>
<pre><code>mini-buildd-bootstrap-apt &lt;ENDPOINT&gt; [auto] (as user root)</code></pre><h2>DESCRIPTION</h2>
<p>Automated TOFU-style archive keyring package installation from any mini-buildd endpoint.</p>
<p>You may override automatic perusal of 'codename' (your system) and/or 'identity' (mini-buildd's identity) calling us like so:</p>
<p>MBD_CODENAME=foo MBD_IDENTITY=bar MBD_APT_LINE=&quot;deb ...&quot; mini-buildd-bootstrap-apt ...</p>
<p>This may be useful if computation fails (tools not available) or is wrong for some reason.</p>
