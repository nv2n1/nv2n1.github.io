---
title: "nvme-stas(7)"
name: "nvme-stas"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nvme-stas/"
description: "nvme-stas – NVMe over Fabrics STorage Appliance Services"
---

<p>nvme-stas – NVMe over Fabrics STorage Appliance Services</p> <h2>INTRODUCTION</h2>
<p>This page describes the services provided by the nvme-stas package.</p>
<p>nvme-stas is composed of two services, <b>stafd</b>(8) and <b>stacd</b>(8), running on a host computer (the NVMe Host).</p> <h3>STorage Appliance Finder (stafd)</h3>
<p>The tasks performed by stafd include:</p>

<p>•Register for mDNS service type <i>_nvme-disc._tcp</i> with Avahi, the service discovery daemon. This allows stafd to automatically locate Central or Direct Discovery Controllers (CDC, DDC) with zero-configuration networking (zeroconf). stafd also allows users to manually enter CDCs and DDCs in a configuration file (/etc/stas/stafd.conf) when users prefer not to enable mDNS-based zeroconf.</p>

<p>•Connect to discovered or configured CDCs or DDCs.</p>

<p>•Retrieve the list of NVMe subsystem IO Controllers or Discovery Controller referrals from the Discovery Log Page using the NVMe command &quot;Get Log Page&quot;.</p>

<p>•Maintain a cache of the discovery log pages.</p>

<p>•Provide a D-Bus API where other applications can interact with stafd. This API can be used, for example, to retrieve the list of cached discovery log pages.</p> <h3>STorage Appliance Connector (stacd)</h3>
<p>The tasks performed by stacd include:</p>

<p>•Read the list of storage subsystems (i.e., discovery log pages) from stafd over the D-Bus API.</p>

<p>•Similar to stafd, stacd can also read a list of storage subsystems to connect to from a configuration file: (/etc/stas/stacd.conf).</p>

<p>•Set up the I/O controller connections to each storage subsystem.</p>

<p>•Provide a D-Bus API where other applications can interact with stacd. For example, an application could retrieve the list of I/O controllers that stacd connected to.</p> <h3>System configuration</h3>
<p>A host must be provided with a Host NQN and a Host ID. nvme-stas will not run without these two mandatory configuration parameters. To follow in the footsteps of nvme-cli and libnvme, nvme-stas will use the same Host NQN and ID that nvme-cli and libnvme use by default. In other words, nvme-stas will read the Host NQN and ID from these two files by default:</p>

<p>•/etc/nvme/hostnqn</p>

<p>•/etc/nvme/hostid</p>
<p>Using the same configuration files will ensure consistency between nvme-stas, nvme-cli, and libnvme. On the other hand, nvme-stas can operate with a different Host NQN and/or ID. In that case, one can specify them in /etc/stas/sys.conf.</p>
<p> <br/> A new optional configuration parameters introduced in TP8010, the <br/> Host Symbolic Name, can also be specified in /etc/stas/sys.conf. <br/> The documentation for /etc/stas/sys.conf <br/> can be found /etc/stas/sys.conf.doc. <br/> .PP</p> <h2>SEE ALSO</h2>
<p><b>stacctl</b>(1), <b>stacd.conf</b>(5), <b>stacd.service</b>(8), <b>stacd</b>(8), <b>stafctl</b>(1), <b>stafd.conf</b>(5), <b>stafd.service</b>(8), <b>stafd</b>(8),</p>
