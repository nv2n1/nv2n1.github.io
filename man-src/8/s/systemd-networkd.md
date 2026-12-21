---
title: "systemd-networkd(8)"
name: "systemd-networkd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-networkd/"
description: "systemd-networkd.service, systemd-networkd – Network manager"
---

<p>systemd-networkd.service, systemd-networkd – Network manager</p> <h2>SYNOPSIS</h2>
<p>systemd-networkd.service</p><p>/usr/lib/systemd/systemd-networkd</p><h2>DESCRIPTION</h2>
<p><b>systemd-networkd</b> is a system service that manages networks. It detects and configures network devices as they appear, as well as creating virtual network devices.</p>
<p>Certain low-level settings of physical network devices (e.g. device names and altnames) as well as the creation of SR-IOV virtual functions on physical network interfaces may be managed by <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8) according to the contents of <b>systemd.link</b>(5) files.</p>
<p><b>systemd-networkd</b> will create &quot;virtual&quot; network devices (e.g. bridges and tunnels) based on the configuration in <b>systemd.netdev</b>(5) files, respecting the [Match] sections in those files.</p>
<p><b>systemd-networkd</b> will manage network addresses and routes for any link for which it finds a .network file with an appropriate [Match] section, see <b>systemd.network</b>(5). For those links, it will flush existing network addresses and routes when bringing up the device (except when directed not to). Any links not matched by one of the .network files will be ignored. It is also possible to explicitly tell systemd-networkd to ignore a link by using the <i>Unmanaged=yes</i> option, see <b>systemd.network</b>(5).</p>
<p>When systemd-networkd exits, it generally leaves existing network devices and configuration intact. This makes it possible to transition from the initrd and to restart the service without breaking connectivity. This also means that when configuration is updated and systemd-networkd is restarted, netdev interfaces for which configuration was removed will not be dropped, and may need to be cleaned up manually.</p>
<p><b>systemd-networkd</b> may be introspected and controlled at runtime using <b><a href="/docs/linux/man/1-networkctl/">networkctl</a></b>(1).</p>
<p>See <b>org.freedesktop.network1</b>(5) and <b>org.freedesktop.LogControl1</b>(5) for a description of the D-Bus API.</p> <h2>CONFIGURATION FILES</h2>
<p>The configuration files are read from the files located in the system network directory /usr/lib/systemd/network, the volatile runtime network directory /run/systemd/network and the local administration network directory /etc/systemd/network.</p>
<p>Networks are configured in .network files, see <b>systemd.network</b>(5), and virtual network devices are configured in .netdev files, see <b>systemd.netdev</b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-networkctl/">networkctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.link</b>(5), <b>systemd.network</b>(5), <b>systemd.netdev</b>(5), <b>systemd-networkd-wait-online.service</b>(8), <b>systemd-network-generator.service</b>(8), <b>org.freedesktop.network1</b>(5)</p>
