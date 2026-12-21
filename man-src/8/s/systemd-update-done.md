---
title: "systemd-update-done(8)"
name: "systemd-update-done"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-update-done/"
description: "systemd-update-done.service, systemd-update-done – Mark /etc/ and /var/ as fully updated"
---

<p>systemd-update-done.service, systemd-update-done – Mark /etc/ and /var/ as fully updated</p> <h2>SYNOPSIS</h2>
<p>systemd-update-done.service</p><p>/usr/lib/systemd/systemd-update-done</p><h2>DESCRIPTION</h2>
<p>systemd-update-done.service is a service that is invoked as part of the first boot after the vendor operating system resources in /usr/ have been updated. This is useful to implement offline updates of /usr/ which might require updates to /etc/ or /var/ on the following boot.</p>
<p>systemd-update-done.service updates the file modification time (mtime) stored in and &quot;on&quot; the files /etc/.updated and /var/.updated to the modification time of the /usr/ directory, unless the stamp files are already newer. (The timestamp is stored as the mtime field on the file, but also <i>in</i> the file to support filesystems that do not store full timestamp precision.)</p>
<p>Services that shall run after offline upgrades of /usr/ should order themselves before systemd-update-done.service, and use the <i>ConditionNeedsUpdate=</i> (see <b>systemd.unit</b>(5)) condition to make sure to run when /etc/ or /var/ are older than /usr/ according to the modification times of the files described above. This requires that updates to /usr/ are always followed by an update of the modification time of /usr/, for example by invoking <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) on it.</p>
<p>Note that if the <i>systemd.condition_needs_update=</i> kernel command line option is used it overrides the <i>ConditionNeedsUpdate=</i> unit condition checks. In that case systemd-update-done.service will not reset the condition state until a follow-up reboot where the kernel switch is not specified anymore.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--root=</b><b></b><i>root</i></p>
<p>Takes a directory path as an argument. The program will operate on paths below the specified root directory.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.unit</b>(5), <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1)</p>
