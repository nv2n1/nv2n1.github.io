---
title: "systemd-rfkill(8)"
name: "systemd-rfkill"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-rfkill/"
description: "systemd-rfkill.service, systemd-rfkill.socket, systemd-rfkill – Load and save the RF kill switch state at boot and change"
---

<p>systemd-rfkill.service, systemd-rfkill.socket, systemd-rfkill – Load and save the RF kill switch state at boot and change</p> <h2>SYNOPSIS</h2>
<p>systemd-rfkill.service</p><p>systemd-rfkill.socket</p><p>/usr/lib/systemd/systemd-rfkill</p><h2>DESCRIPTION</h2>
<p>systemd-rfkill.service is a service that restores the RF kill switch state at early boot and saves it on each change. On disk, the RF kill switch state is stored in /var/lib/systemd/rfkill/.</p> <h2>KERNEL COMMAND LINE</h2>
<p><b>systemd-rfkill</b> understands the following kernel command line parameter. See also <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7).</p>
<p><i>systemd.restore_state=</i></p>
<p>Takes a boolean argument. Defaults to &quot;1&quot;. If &quot;0&quot;, does not restore the rfkill settings on boot. However, settings will still be stored on shutdown.</p><p>Added in version 227.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
