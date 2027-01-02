---
title: "ostree-admin-instutil(1)"
name: "ostree-admin-instutil"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-instutil/"
description: "ostree-admin-instutil – Utility functions intended primarily for operating system installation programs"
---

<p>ostree-admin-instutil – Utility functions intended primarily for operating system installation programs</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin instutil {SUBCOMMAND} [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>Use the subcommands to toggle admin installation utilities for selinux policies and kernel arguments.</p> <h2>SUBCOMMANDS</h2>
<p><b>selinux-ensure-labeled</b> [SUBPATH PREFIX]</p>

<p>Ensure all files and directories are labeled according to SELinux policy of the first deployment.</p>
<p><b>set-kargs</b> [--merge] [--import-proc-cmdline] [--append=&quot;NAME=VALUE&quot;] [--replace=&quot;NAME=VALUE&quot;] [MORE_APPEND_ARGS]</p>

<p>Replace the kernel arguments of the default deployment. The new arguments are based on an empty list (the default), the current options (--merge), or the arguments of the loaded kernel (--import-proc-cmdline), and new options either are added to the end (--append=&quot;NAME=VALUE&quot;) or replace existing arguments of the same name (--replace=&quot;NAME=VALUE&quot;).</p>
