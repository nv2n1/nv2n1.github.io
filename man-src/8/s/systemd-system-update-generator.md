---
title: "systemd-system-update-generator(8)"
name: "systemd-system-update-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-system-update-generator/"
description: "systemd-system-update-generator – Generator for redirecting boot to offline update mode"
---

<p>systemd-system-update-generator – Generator for redirecting boot to offline update mode</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-system-update-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-system-update-generator is a generator that automatically redirects the boot process to system-update.target, if /system-update or /etc/system-update exists. This is required to implement the logic explained in the <b>systemd.offline-updates</b>(7).</p>
<p>systemd-system-update-generator implements <b>systemd.generator</b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.special</b>(7)</p>
