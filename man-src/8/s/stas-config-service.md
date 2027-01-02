---
title: "stas-config@.service(8)"
name: "stas-config-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stas-config-service/"
description: "stas-config@.service – Used for auto-generation of nvme-stas configuration files."
---

<p>stas-config@.service – Used for auto-generation of nvme-stas configuration files.</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system/stas-config@.service</code></pre><h2>DESCRIPTION</h2>
<p>This service is used for the automatic run-time generation of NVMe configuration located in /etc/nvme (e.g. /etc/nvme/hostnqn). This is needed by <b>stacd.service</b>(8) and <b>stafd.service</b>(8).</p> <h2>SEE ALSO</h2>
<p><b>stacd</b>(8) <b>stafd</b>(8)</p>
