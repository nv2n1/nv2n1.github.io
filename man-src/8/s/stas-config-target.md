---
title: "stas-config.target(8)"
name: "stas-config-target"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stas-config-target/"
description: "stas-config.target – Used to synchronize the start of nvme-stas processes"
---

<p>stas-config.target – Used to synchronize the start of nvme-stas processes</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system/stas-config.target</code></pre><h2>DESCRIPTION</h2>
<p>This target is used as a synchronization point before starting <b>stacd.service</b>(8) and <b>stafd.service</b>(8).</p>
<p>It ensures that /etc/nvme/hostnqn and /etc/nvme/hostid are present before starting <b>stacd.service</b>(8) and <b>stafd.service</b>(8).</p> <h2>SEE ALSO</h2>
<p><b>stacd</b>(8) <b>stafd</b>(8)</p>
