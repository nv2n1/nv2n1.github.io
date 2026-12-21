---
title: "systemd-hostnamed(8)"
name: "systemd-hostnamed"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-hostnamed/"
description: "systemd-hostnamed.service, systemd-hostnamed – Daemon to control system hostname from programs"
---

<p>systemd-hostnamed.service, systemd-hostnamed – Daemon to control system hostname from programs</p> <h2>SYNOPSIS</h2>
<p>systemd-hostnamed.service</p><p>/usr/lib/systemd/systemd-hostnamed</p><h2>DESCRIPTION</h2>
<p>systemd-hostnamed.service is a system service that may be used to change the system's hostname and related machine metadata from user programs. It is automatically activated on request and terminates itself when unused.</p>
<p>It currently offers access to five variables:</p>

<p>•The current hostname (Example: &quot;dhcp-192-168-47-11&quot;)</p>

<p>•The static (configured) hostname (Example: &quot;lennarts-computer&quot;)</p>

<p>•The pretty hostname (Example: &quot;Lennart's Computer&quot;)</p>

<p>•A suitable icon name for the local host (Example: &quot;computer-laptop&quot;)</p>

<p>•A chassis type (Example: &quot;tablet&quot;)</p>
<p>The static hostname is stored in /etc/hostname, see <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5) for more information. The pretty hostname, chassis type, and icon name are stored in /etc/machine-info, see <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5).</p>
<p>The tool <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1) is a command line client to this service.</p>
<p>See <b>org.freedesktop.hostname1</b>(5) and <b>org.freedesktop.LogControl1</b>(5) for a description of the D-Bus API.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5), <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5), <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1), <b><a href="/docs/linux/man/2-sethostname/">sethostname</a></b>(2), <b>org.freedesktop.hostname1</b>(5)</p>
