---
title: "systemd-importd(8)"
name: "systemd-importd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-importd/"
description: "systemd-importd.service, systemd-importd – VM and container image import and export service"
---

<p>systemd-importd.service, systemd-importd – VM and container image import and export service</p> <h2>SYNOPSIS</h2>
<p>systemd-importd.service</p><p>/usr/lib/systemd/systemd-importd</p><h2>DESCRIPTION</h2>
<p><b>systemd-importd</b> is a system service that allows importing, exporting and downloading of disk images. It provides the implementation for <b>importctl</b>(1)'s <b>pull-raw</b>, <b>pull-tar</b>, <b>import-raw</b>, <b>import-tar</b>, <b>import-fs</b>, <b>export-raw</b>, and <b>export-tar</b> commands.</p>
<p>See <b><a href="/docs/linux/man/5-org-freedesktop-import1/">org.freedesktop.import1</a></b>(5) and <b><a href="/docs/linux/man/5-org-freedesktop-logcontrol1/">org.freedesktop.LogControl1</a></b>(5) for a description of the D-Bus API.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>importctl</b>(1), <b><a href="/docs/linux/man/8-systemd-machined-service/">systemd-machined.service</a></b>(8), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b><a href="/docs/linux/man/5-org-freedesktop-import1/">org.freedesktop.import1</a></b>(5)</p>
