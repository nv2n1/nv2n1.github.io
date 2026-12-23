---
title: "systemd-hibernate-clear.service(8)"
name: "systemd-hibernate-clear-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-hibernate-clear-service/"
description: "systemd-hibernate-resume.service, systemd-hibernate-clear.service, systemd-hibernate-resume – Resume from hibernation"
---

<p>systemd-hibernate-resume.service, systemd-hibernate-clear.service, systemd-hibernate-resume – Resume from hibernation</p> <h2>SYNOPSIS</h2>
<p>systemd-hibernate-resume.service</p><p>systemd-hibernate-clear.service</p><p>/usr/lib/systemd/systemd-hibernate-resume</p><h2>DESCRIPTION</h2>
<p>systemd-hibernate-resume.service initiates the resume from hibernation.</p>
<p><b>systemd-hibernate-resume</b> only supports the in-kernel hibernation implementation, see <b>Swap suspend</b>[1]. Internally, it works by writing the major:minor of selected device node to /sys/power/resume, along with the offset in memory pages (/sys/power/resume_offset) if supported.</p>
<p>The resume device node is either passed directly through arguments, or automatically acquired from kernel command line options and/or <i>HibernateLocation</i> EFI variable. The latter will normally be cleared by systemd-hibernate-resume.service on resumption. If a stale variable is detected, it would be cleared by systemd-hibernate-clear.service.</p>
<p>Failing to initiate a resume is not an error condition. It may mean that there was no resume image (e. g. if the system has been simply powered off and not hibernated). In such cases, the boot is ordinarily continued.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-hibernate-resume-generator/">systemd-hibernate-resume-generator</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Swap suspend</dd>
</dl>
<p>https://docs.kernel.org/power/swsusp.html</p>
