---
title: "systemd-factory-reset-generator(8)"
name: "systemd-factory-reset-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-factory-reset-generator/"
description: "systemd-factory-reset-generator – Pull factory-reset-now.target into the initial boot transaction when factory reset has been requested"
---

<p>systemd-factory-reset-generator – Pull factory-reset-now.target into the initial boot transaction when factory reset has been requested</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-factory-reset-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-factory-reset-generator is a generator that pulls factory-reset-now.target into the initial boot transaction when the factory reset operation has been requested, either via the <i>systemd.factory_reset=</i> kernel command line option or via the <i>FactoryResetRequest</i> EFI variable.</p>
<p>systemd-factory-reset-generator implements <b>systemd.generator</b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-factory-reset</b>(8), <b>Factory Reset</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Factory Reset</dd>
</dl>
<p>https://systemd.io/FACTORY_RESET</p>
