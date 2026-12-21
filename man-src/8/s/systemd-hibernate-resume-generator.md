---
title: "systemd-hibernate-resume-generator(8)"
name: "systemd-hibernate-resume-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-hibernate-resume-generator/"
description: "systemd-hibernate-resume-generator – Unit generator for resume= kernel parameter"
---

<p>systemd-hibernate-resume-generator – Unit generator for resume= kernel parameter</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-hibernate-resume-generator</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-hibernate-resume-generator</b> is a generator that initiates the procedure to resume the system from hibernation. When <b>resume=</b> kernel command line option or <i>HibernateLocation</i> EFI variable is detected, it enables the <b>systemd-hibernate-resume.service</b>(8) unit, which will instruct the kernel to resume the system from the hibernation image.</p> <h2>KERNEL COMMAND LINE</h2>
<p>systemd-hibernate-resume-generator understands the following kernel command line parameters:</p>
<p><i>resume=</i></p>
<p>Takes a path to the resume device. Both persistent block device paths like /dev/disk/by-foo/bar and <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5)-style specifiers like &quot;FOO=bar&quot; are supported.</p><p>Added in version 217.</p> <p><i>resume_offset=</i></p>
<p>Takes the page offset of the swap space from the resume device. Defaults to &quot;0&quot;.</p><p>Added in version 254.</p> <p><i>resumeflags=</i></p>
<p>Takes the resume device mount options to use. Defaults <i>rootflags=</i> if not specified.</p><p>Added in version 243.</p> <p><i>noresume</i></p>
<p>Do not try to resume from hibernation. If this parameter is present, <i>resume=</i> is ignored.</p><p>Added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-hibernate-resume.service</b>(8), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7)</p>
