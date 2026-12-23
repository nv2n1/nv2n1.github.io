---
title: "systemd-loop@.service(8)"
name: "systemd-loop-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-loop-service/"
description: "systemd-loop@.service – Attach a loopback block device"
---

<p>systemd-loop@.service – Attach a loopback block device</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-loop@path.service</code></pre><h2>DESCRIPTION</h2>
<p>systemd-loop@.service is a template service that may be used to automatically attach a loopback block device at boot (or later). Its instance string may reference an (escaped) file system path pointing to a disk image to attach as loopback block device. Use <b><a href="/docs/linux/man/1-systemd-escape/">systemd-escape</a></b>(1)'s <b>--path</b> to properly escape a file system path.</p>
<p>This unit invokes <b>systemd-dissect --attach --quiet --loop-ref-auto</b> on the specified files, see <b>systemd-dissect</b>(1) for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-dissect</b>(1), <b>systemd-import-generator</b>(8)</p>
