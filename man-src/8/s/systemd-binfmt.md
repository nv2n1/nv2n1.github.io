---
title: "systemd-binfmt(8)"
name: "systemd-binfmt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-binfmt/"
description: "systemd-binfmt.service, systemd-binfmt – Configure additional binary formats for executables at boot"
---

<p>systemd-binfmt.service, systemd-binfmt – Configure additional binary formats for executables at boot</p> <h2>SYNOPSIS</h2>
<p>systemd-binfmt.service</p><p>/usr/lib/systemd/systemd-binfmt</p><h2>DESCRIPTION</h2>
<p>systemd-binfmt.service is an early boot service that registers additional binary formats for executables in the kernel.</p>
<p>See <b>binfmt.d</b>(5) for information about the configuration of this service.</p> <h2>OPTIONS</h2>
<p><b>--unregister</b></p>
<p>If passed, instead of registering configured binary formats in the kernel, the reverse operation is executed: all currently registered binary formats are unregistered from the kernel.</p><p>Added in version 246.</p> <p><b>--cat-config</b></p>
<p>Copy the contents of config files to standard output. Before each file, the filename is printed as a comment.</p>
<p><b>--tldr</b></p>
<p>Copy the contents of config files to standard output. Only the &quot;interesting&quot; parts of the configuration files are printed, comments and empty lines are skipped. Before each file, the filename is printed as a comment.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>binfmt.d</b>(5), <b>wine</b>(8)</p>
