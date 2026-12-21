---
title: "systemd-shutdown(8)"
name: "systemd-shutdown"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-shutdown/"
description: "systemd-poweroff.service, systemd-halt.service, systemd-reboot.service, systemd-kexec.service, systemd-shutdown – System shutdown logic"
---

<p>systemd-poweroff.service, systemd-halt.service, systemd-reboot.service, systemd-kexec.service, systemd-shutdown – System shutdown logic</p> <h2>SYNOPSIS</h2>
<p>systemd-poweroff.service</p><p>systemd-halt.service</p><p>systemd-reboot.service</p><p>systemd-kexec.service</p><p>/usr/lib/systemd/systemd-shutdown</p><p>/usr/lib/systemd/system-shutdown/</p><h2>DESCRIPTION</h2>
<p>systemd-poweroff.service is a system service that is pulled in by poweroff.target and is responsible for the actual system power-off operation. Similarly, systemd-halt.service is pulled in by halt.target, systemd-reboot.service by reboot.target and systemd-kexec.service by kexec.target to execute the respective actions.</p>
<p>When these services are run, they ensure that PID 1 is replaced by the /usr/lib/systemd/systemd-shutdown binary which is then responsible for the actual shutdown. Before shutting down, this binary will try to unmount all remaining file systems (or at least remount them read-only), disable all remaining swap devices, detach all remaining storage devices and kill all remaining processes.</p>
<p>It is necessary to have this code in a separate binary because otherwise rebooting after an upgrade might be broken — the running PID 1 could still depend on libraries which are not available any more, thus keeping the file system busy, which then cannot be re-mounted read-only.</p>
<p>Shortly before executing the actual system power-off/halt/reboot/kexec, <b>systemd-shutdown</b> will run all executables in /usr/lib/systemd/system-shutdown/. Those executables are called with one argument: either &quot;poweroff&quot;, &quot;halt&quot;, &quot;reboot&quot;, or &quot;kexec&quot;, depending on the chosen action. All executables in this directory are executed in parallel, and execution of the action is not continued before all executables finished. (A safety timeout of 90s is applied however.) Note that these executables are run <i>after</i> all services have been shut down, and after most mounts have been unmounted (the root file system as well as /run/ and various API file systems are still around though). This means any programs dropped into this directory must be prepared to run in such a limited execution environment and not rely on external services or hierarchies such as /var/ to be around (or writable).</p>
<p>Note that systemd-poweroff.service (and the related units) should never be executed directly. Instead, trigger system shutdown with a command such as &quot;systemctl poweroff&quot;.</p>
<p>Another form of shutdown is provided by the <b>systemd-soft-reboot.service</b>(8) functionality. It reboots only the OS userspace, leaving the kernel, firmware, and hardware as it is.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd.special</b>(7), <b><a href="/docs/linux/man/2-reboot/">reboot</a></b>(2), <b>systemd-suspend.service</b>(8), <b>systemd-soft-reboot.service</b>(8), <b><a href="/docs/linux/man/7-bootup/">bootup</a></b>(7)</p>
