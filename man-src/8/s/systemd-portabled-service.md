---
title: "systemd-portabled.service(8)"
name: "systemd-portabled-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-portabled-service/"
description: "systemd-portabled.service, systemd-portabled – Portable service manager"
---

<p>systemd-portabled.service, systemd-portabled – Portable service manager</p> <h2>SYNOPSIS</h2>
<p>systemd-portabled.service</p><p>/usr/lib/systemd/systemd-portabled</p><h2>DESCRIPTION</h2>
<p><b>systemd-portabled</b> is a system service that may be used to attach, detach and inspect portable service images.</p>
<p>Most of <b>systemd-portabled</b>'s functionality is accessible through the <b>portablectl</b>(1) command.</p>
<p>See the <b>Portable Services</b>[1] page for details about the concepts this service implements.</p>
<p>See <b><a href="/docs/linux/man/5-org-freedesktop-portable1/">org.freedesktop.portable1</a></b>(5) and <b><a href="/docs/linux/man/5-org-freedesktop-logcontrol1/">org.freedesktop.LogControl1</a></b>(5) for a description of the D-Bus API.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>portablectl</b>(1), <b><a href="/docs/linux/man/5-org-freedesktop-portable1/">org.freedesktop.portable1</a></b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Portable Services</dd>
</dl>
<p>https://systemd.io/PORTABLE_SERVICES</p>
