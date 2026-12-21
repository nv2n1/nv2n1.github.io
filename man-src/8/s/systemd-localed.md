---
title: "systemd-localed(8)"
name: "systemd-localed"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-localed/"
description: "systemd-localed.service, systemd-localed – Locale bus mechanism"
---

<p>systemd-localed.service, systemd-localed – Locale bus mechanism</p> <h2>SYNOPSIS</h2>
<p>systemd-localed.service</p><p>/usr/lib/systemd/systemd-localed</p><h2>DESCRIPTION</h2>
<p>systemd-localed.service is a system service that may be used as mechanism to change the system locale settings, as well as the console key mapping and default X11 key mapping. systemd-localed is automatically activated on request and terminates itself when it is unused.</p>
<p>The tool <b><a href="/docs/linux/man/1-localectl/">localectl</a></b>(1) is a command line client to this service.</p>
<p>See <b>org.freedesktop.locale1</b>(5) and <b>org.freedesktop.LogControl1</b>(5) for a description of the D-Bus API.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>locale.conf</b>(5), <b>vconsole.conf</b>(5), <b><a href="/docs/linux/man/1-localectl/">localectl</a></b>(1), <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), <b>org.freedesktop.locale1</b>(5)</p>
