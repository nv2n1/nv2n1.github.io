---
title: "systemd-remount-fs(8)"
name: "systemd-remount-fs"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-remount-fs/"
description: "systemd-remount-fs.service, systemd-remount-fs – Remount root and kernel file systems"
---

<p>systemd-remount-fs.service, systemd-remount-fs – Remount root and kernel file systems</p> <h2>SYNOPSIS</h2>
<p>systemd-remount-fs.service</p><p>/usr/lib/systemd/systemd-remount-fs</p><h2>DESCRIPTION</h2>
<p>systemd-remount-fs.service is an early boot service that applies mount options listed in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), or gathered from the partition table (when <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) is active) to the root file system, the /usr/ file system, and the kernel API file systems. This is required so that the mount options of these file systems — which are pre-mounted by the kernel, the initrd, container environments or system manager code — are updated to those configured in /etc/fstab and the other sources. This service ignores normal file systems and only changes the root file system (i.e. /), /usr/, and the virtual kernel API file systems such as /proc/, /sys/ or /dev/. This service executes no operation if no configuration is found (/etc/fstab does not exist or lists no entries for the mentioned file systems, or the partition table does not contain relevant entries).</p>
<p>For a longer discussion of kernel API file systems see <b>API File Systems</b>[1].</p>
<p>Note: systemd-remount-fs.service is usually pulled in by <b><a href="/docs/linux/man/8-systemd-fstab-generator/">systemd-fstab-generator</a></b>(8), hence it is also affected by the kernel command line option <i>fstab=</i>, which may be used to disable the generator. It may also be pulled in by <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8), which is affected by <i>systemd.gpt_auto</i> and other options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-systemd-fstab-generator/">systemd-fstab-generator</a></b>(8), <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>API File Systems</dd>
</dl>
<p>https://systemd.io/API_FILE_SYSTEMS</p>
