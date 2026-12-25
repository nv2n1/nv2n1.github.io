---
title: "systemd-modules-load(8)"
name: "systemd-modules-load"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-modules-load/"
description: "systemd-modules-load.service, systemd-modules-load – Load kernel modules at boot"
---

<p>systemd-modules-load.service, systemd-modules-load – Load kernel modules at boot</p> <h2>SYNOPSIS</h2>
<p>systemd-modules-load.service</p><p>/usr/lib/systemd/systemd-modules-load</p><h2>DESCRIPTION</h2>
<p>systemd-modules-load.service is an early boot service that loads kernel modules. It reads static configuration from files in /usr/ and /etc/, but also runtime configuration from /run/ and the kernel command line (see below).</p>
<p>See <b>modules-load.d</b>(5) for information about the configuration format of this service and paths where configuration files can be created.</p> <h2>KERNEL COMMAND LINE</h2>
<p>systemd-modules-load.service understands the following kernel command line parameters:</p>
<p><i>modules_load=</i>, <i>rd.modules_load=</i></p>
<p>Takes a comma-separated list of kernel modules to statically load during early boot. The option prefixed with &quot;rd.&quot; is read in the initrd only.</p><p>Added in version 187.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>modules-load.d</b>(5)</p>
