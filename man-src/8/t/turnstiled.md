---
title: "turnstiled(8)"
name: "turnstiled"
section: "8"
letter: "t"
url: "/docs/linux/man/8-turnstiled/"
description: "turnstiled – the main session management daemon"
---

<p>turnstiled – the main session management daemon</p> <h2>SYNOPSIS</h2>
<pre><code>turnstiled [config_path]</code></pre><h2>DESCRIPTION</h2>
<p><b>turnstiled</b> is a daemon that tracks user sessions and optionally spawns and manages service managers for them.</p>
<p>For configuration, see <b>turnstiled.conf</b>(5).</p>
<p>Upon user login, it spawns an instance of the chosen service manager for the user, while upon last logout, it shuts down this instance (unless configured to linger).</p>
<p>User logins and logouts are communicated via <b>pam_turnstile</b>(8).</p>
<p>The daemon itself takes no options other than possibly a configuration file path as its sole argument. If not provided, the default path is used, typically <i>/etc/turnstile/turnstiled.conf</i>.</p> <h2>XDG_RUNTIME_DIR MANAGEMENT</h2>
<p>The daemon can also serve as the manager of the <i>$XDG_RUNTIME_DIR</i> environment variable and directory.</p> <h2>ENVIRONMENT</h2>
<p><b>TURNSTILED_LINGER_ENABLE_FORCE</b></p>
<p>If set during daemon startup (to any value), enable lingering even if rundir management is disabled. This is primarily for people who want to use the linger functionality and have worked around the problem in their own rundir management system. Enabling this without having worked around the problem may lead to unfortunate consequences.</p><p>Of course, lingering still has to be enabled in the configuration.</p>
