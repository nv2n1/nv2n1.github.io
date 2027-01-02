---
title: "kylin-wlcom-wrapper(1)"
name: "kylin-wlcom-wrapper"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kylin-wlcom-wrapper/"
description: "kylin-wlcom-wrapper – Wrapper to manage kylin-wlcom.target lifecycle in user session"
---

<p>kylin-wlcom-wrapper – Wrapper to manage kylin-wlcom.target lifecycle in user session</p> <h2>SYNOPSIS</h2>
<pre><code>kylin-wlcom-wrapper</code></pre><h2>DESCRIPTION</h2>
<p><b>kylin-wlcom-wrapper</b> is a systemd user session manager designed for Kylin OS Wayland compositor sessions. It cleans up stale environment variables (such as DISPLAY, WAYLAND_DISPLAY, and XDG_*), starts the <i>kylin-wlcom.target</i> unit, and monitors its state to ensure clean session startup and reliable exit.</p>
<p>This program is typically started by a display manager (e.g., LightDM) at user login.</p> <h2>OPTIONS</h2>
<p>None. The program takes no command-line arguments.</p> <h2>LOGGING</h2>
<p>All messages are sent to the systemd journal. You can use the following command to view the logs:</p>

<p>journalctl --user -t kylin-wlcom-wrapper</p> <h2>EXAMPLE</h2>
<p>In a display manager's session script:</p>

<p>exec /usr/bin/kylin-wlcom-wrapper</p> <h2>FILES</h2>
<p><b>/usr/lib/systemd/user/kylin-wlcom.target</b> The systemd user target unit managed by this wrapper.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Kylin OS Development Team</p>
