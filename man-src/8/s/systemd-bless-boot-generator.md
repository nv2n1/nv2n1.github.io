---
title: "systemd-bless-boot-generator(8)"
name: "systemd-bless-boot-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-bless-boot-generator/"
description: "systemd-bless-boot-generator – Pull systemd-bless-boot.service into the initial boot transaction when boot counting is in effect"
---

<p>systemd-bless-boot-generator – Pull systemd-bless-boot.service into the initial boot transaction when boot counting is in effect</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-bless-boot-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-bless-boot-generator is a generator that pulls systemd-bless-boot.service into the initial boot transaction when boot counting, as implemented by <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7), is enabled.</p>
<p>systemd-bless-boot-generator implements <b><a href="/docs/linux/man/7-systemd-generator/">systemd.generator</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-bless-boot-service/">systemd-bless-boot.service</a></b>(8), <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7)</p>
