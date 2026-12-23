---
title: "systemd-quotacheck-root.service(8)"
name: "systemd-quotacheck-root-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-quotacheck-root-service/"
description: "systemd-quotacheck@.service, systemd-quotacheck-root.service, systemd-quotacheck – File system quota checker logic"
---

<p>systemd-quotacheck@.service, systemd-quotacheck-root.service, systemd-quotacheck – File system quota checker logic</p> <h2>SYNOPSIS</h2>
<p>systemd-quotacheck@.service</p><p>systemd-quotacheck-root.service</p><p>/usr/lib/systemd/systemd-quotacheck</p><h2>DESCRIPTION</h2>
<p>systemd-quotacheck@.service and systemd-quotacheck-root.service are services responsible for file system quota checks. They run once at boot after all necessary file systems are mounted. They are pulled in only if at least one file system has quotas enabled.</p> <h2>KERNEL COMMAND LINE</h2>
<p>systemd-quotacheck understands one kernel command line parameter:</p>
<p><i>quotacheck.mode=</i></p>
<p>One of &quot;auto&quot;, &quot;force&quot;, &quot;skip&quot;. Controls the mode of operation. The default is &quot;auto&quot;, and ensures that file system quota checks are done when the file system quota checker deems them necessary. &quot;force&quot; unconditionally results in full file system quota checks. &quot;skip&quot; skips any file system quota checks.</p><p>Added in version 186.</p> <h2>CREDENTIALS</h2>
<p><b>systemd-quotacheck</b> supports the service credentials logic as implemented by <i>ImportCredential=</i>/<i>LoadCredential=</i>/<i>SetCredential=</i> (see <b>systemd.exec</b>(5) for details). The following credentials are used when passed in:</p>
<p><i>quotacheck.mode</i></p>
<p>The contents of the credential is parsed as same as the kernel command line option with the same name. See above for more details.</p><p>Added in version 258.</p> <p>Note that by default the systemd-quotacheck@.service and systemd-quotacheck-root.service unit files are set up to inherit <i>quotacheck.mode</i> credential from the service manager.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b>systemd-fsck@.service</b>(8)</p>
