---
title: "systemd-fsck-usr.service(8)"
name: "systemd-fsck-usr-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-fsck-usr-service/"
description: "systemd-fsck@.service, systemd-fsck-root.service, systemd-fsck-usr.service, systemd-fsck – File system checker logic"
---

<p>systemd-fsck@.service, systemd-fsck-root.service, systemd-fsck-usr.service, systemd-fsck – File system checker logic</p> <h2>SYNOPSIS</h2>
<p>systemd-fsck@.service</p><p>systemd-fsck-root.service</p><p>systemd-fsck-usr.service</p><p>/usr/lib/systemd/systemd-fsck</p><h2>DESCRIPTION</h2>
<p>systemd-fsck@.service, systemd-fsck-root.service, and systemd-fsck-usr.service are services responsible for file system checks. They are instantiated for each device that is configured for file system checking. systemd-fsck-root.service and systemd-fsck-usr.service are responsible for file system checks on the root and /usr file system, respectively, but only if the root filesystem was not checked in the initrd. systemd-fsck@.service is used for all other file systems and for the root file system in the initrd.</p>
<p>These services are started at boot if <b>passno</b> in /etc/fstab for the file system is set to a value greater than zero, but only if it is also configured to be mounted at boot (i.e. without &quot;noauto&quot; option). The file system check for root is performed before the other file systems. Other file systems may be checked in parallel, except when they are on the same rotating disk.</p>
<p>systemd-fsck does not know any details about specific filesystems, and simply executes file system checkers specific to each filesystem type (fsck.<i>type</i>). These checkers will decide if the filesystem should actually be checked based on the time since last check, number of mounts, unclean unmount, etc.</p>
<p>systemd-fsck-root.service and systemd-fsck-usr.service will activate reboot.target if <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) returns the &quot;System should reboot&quot; condition, or emergency.target if <b>fsck</b> returns the &quot;Filesystem errors left uncorrected&quot; condition.</p>
<p>systemd-fsck@.service will fail if <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) returns either the &quot;System should reboot&quot; or the &quot;Filesystem errors left uncorrected&quot; condition. For filesystems listed in /etc/fstab without &quot;nofail&quot; or &quot;noauto&quot; options, local-fs.target will then activate emergency.target.</p> <h2>KERNEL COMMAND LINE</h2>
<p><b>systemd-fsck</b> understands these kernel command line parameters:</p>
<p><i>fsck.mode=</i></p>
<p>One of &quot;auto&quot;, &quot;force&quot;, &quot;skip&quot;. Controls the mode of operation. The default is &quot;auto&quot;, and ensures that file system checks are done when the file system checker deems them necessary. &quot;force&quot; unconditionally results in full file system checks. &quot;skip&quot; skips any file system checks.</p><p>Added in version 186.</p> <p><i>fsck.repair=</i></p>
<p>One of &quot;preen&quot;, &quot;yes&quot;, &quot;no&quot;. Controls the mode of operation. The default is &quot;preen&quot;, and will automatically repair problems that can be safely fixed. &quot;yes&quot; will answer yes to all questions by fsck and &quot;no&quot; will answer no to all questions.</p><p>Added in version 213.</p> <h2>CREDENTIALS</h2>
<p><b>systemd-fsck</b> supports the service credentials logic as implemented by <i>ImportCredential=</i>/<i>LoadCredential=</i>/<i>SetCredential=</i> (see <b>systemd.exec</b>(5) for details). The following credentials are used when passed in:</p>
<p><i>fsck.mode</i>, <i>fsck.repair</i></p>
<p>The contents of the credentials are parsed as same as the kernel command line options with the same name. See above for more details.</p><p>Added in version 258.</p> <p>Note that by default the systemd-fsck@.service, systemd-fsck-root.service, and systemd-fsck-usr.service unit files are set up to inherit both <i>fsck.mode</i> and <i>fsck.repair</i> credentials from the service manager.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), <b>systemd-quotacheck@.service</b>(8), <b>fsck.btrfs</b>(8), <b>fsck.cramfs</b>(8), <b>fsck.ext4</b>(8), <b>fsck.fat</b>(8), <b>fsck.hfsplus</b>(8), <b>fsck.minix</b>(8), <b>fsck.ntfs</b>(8), <b>fsck.xfs</b>(8)</p>
