---
title: "30-systemd-environment-d-generator(8)"
name: "30-systemd-environment-d-generator"
section: "8"
letter: "3"
url: "/docs/linux/man/8-30-systemd-environment-d-generator/"
description: "systemd-environment-d-generator, 30-systemd-environment-d-generator – Load variables specified by environment.d"
---

<p>systemd-environment-d-generator, 30-systemd-environment-d-generator – Load variables specified by environment.d</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/user-environment-generators/30-systemd-environment-d-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-environment-d-generator is a <b>systemd.environment-generator</b>(7) that reads environment configuration specified by <b>environment.d</b>(5) configuration files and passes it to the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) user manager instance.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd.environment-generator</b>(7), <b>systemd.generator</b>(7)</p>
