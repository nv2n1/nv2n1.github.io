---

title: "needs-restarting(1)"
name: "needs-restarting"
section: "1"
letter: "n"
url: "/docs/linux/man/1-needs-restarting/"
description: "needs-restarting – Report running processes which should be restarted"
---

<p>needs-restarting – Report running processes which should be restarted</p> <h2>SYNOPSIS</h2>
<pre><code>needs-restarting [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>List running processes which might still use files and libraries deleted or updated by recent upgrades. They should be restarted to benefit from the latest updates.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display a help message and exit.</p>
<p><b>-r</b>, <b>--reboothint</b></p>
<p>Only report whether a full reboot is required (returns 1) or not (returns 0).</p>
<p><b>-s</b>, <b>--services</b></p>
<p>List the affected systemd services only.</p> <h2>SEE ALSO</h2>
<p>zypper(8)</p>
