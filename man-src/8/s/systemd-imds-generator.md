---
title: "systemd-imds-generator(8)"
name: "systemd-imds-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-imds-generator/"
description: "systemd-imds-generator – Generator to automatically enable IMDS on supporting environments"
---

<p>systemd-imds-generator – Generator to automatically enable IMDS on supporting environments</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-imds-generator</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-imds-generator</b> is a generator that enables IMDS (Instance Metadata Service) functionality at boot on systems that support it. Specifically it does three things:</p>

<p>•It pulls the systemd-imdsd.socket unit (which activates <b>systemd-imdsd@.service</b>(8)) into the initial transaction, which provides IMDS access to local applications via Varlink IPC.</p>

<p>•It pulls the systemd-imds-early-network.service unit into the initial transaction, which generates a suitable <b><a href="/docs/linux/man/5-systemd-network/">systemd.network</a></b>(5) network configuration file that allows early-boot network access to the IMDS functionality.</p>

<p>•It pulls the systemd-imds-import.service unit into the initial transaction, which automatically imports various credentials from IMDS into the local system, storing them in /run/credstore/.</p>
<p>By default, whether to pull in these services or not is decided based on <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7) information, that detects various IMDS environments automatically. However, this logic may be overridden via <i>systemd.imds=</i>, see below.</p>
<p><b>systemd-imds-generator</b> implements <b><a href="/docs/linux/man/7-systemd-generator/">systemd.generator</a></b>(7).</p> <h2>KERNEL COMMAND LINE</h2>
<p><b>systemd-imds-generator</b> understands the following kernel command line parameters:</p>
<p><i>systemd.imds=</i></p>
<p>Takes a boolean argument or the special value &quot;auto&quot;, and may be used to enable or disable the IMDS logic. Note that this controls only whether the relevant services (as listed above) are automatically pulled into the initial transaction, it has no effect if some other unit or the user explicitly activates the relevant units. If this option is not used (or set to &quot;auto&quot;) automatic detection of IMDS is used, see above.</p><p>Added in version 261.</p> <p><i>systemd.imds.network=</i></p>
<p>Takes one of &quot;off&quot;, &quot;locked&quot;, &quot;unlocked&quot;. Controls whether and how to set up networking for IMDS endpoint access. Unless set to &quot;off&quot; early boot networking is enabled, ensuring that the IMDS endpoint can be reached. If set to &quot;locked&quot; direct access to the IMDS endpoint by regular unprivileged processes is disabled via a &quot;prohibit&quot; route, so that any access must be done through systemd-imdsd@.service or its associated tools. If set to &quot;unlocked&quot; (the default) this &quot;prohibit&quot; route is not created, and regular unprivileged processes can directly contact IMDS.</p><p>Added in version 261.</p> <p><i>systemd.imds.import=</i></p>
<p>Takes a boolean argument. If false the systemd-imds-import.service (see above) is not pulled into the initial transaction, i.e. no credentials are imported from IMDS. Defaults to true in the initrd, and false otherwise.</p><p>Added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-imds</b>(1), <b>systemd-imdsd@.service</b>(8), <b><a href="/docs/linux/man/7-systemd-system-credentials/">systemd.system-credentials</a></b>(7)</p>
