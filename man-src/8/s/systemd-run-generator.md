---
title: "systemd-run-generator(8)"
name: "systemd-run-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-run-generator/"
description: "systemd-run-generator – Generator for invoking commands specified on the kernel command line as system service"
---

<p>systemd-run-generator – Generator for invoking commands specified on the kernel command line as system service</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-run-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-run-generator is a generator that reads the kernel command line and understands three options:</p>
<p>If the <b>systemd.run=</b> option is specified and followed by a command line, a unit named kernel-command-line.service is generated for it and booted into. The service has <i>Type=oneshot</i> set, and has <i>SuccessAction=exit</i> and <i>FailureAction=exit</i> configured by default, thus ensuring that the system is shut down as soon as the command completes. The exit status of the command line is propagated to the invoking container manager, if this applies (which might propagate this further, to the calling shell — e.g. <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1) does this). If this option is used multiple times the unit file will contain multiple <i>ExecStart=</i> lines, to execute all commands in order. The command is started as regular service, i.e. with <i>DefaultDependencies=</i> on.</p>
<p>Use <b>systemd.run_success_action=</b> and <b>systemd.run_failure_action=</b> to tweak how to react to the process completing. In particular assigning &quot;none&quot; will leave the system running after the command completes. For further details on supported arguments, see <b>systemd.unit</b>(5).</p>
<p>systemd-run-generator implements <b>systemd.generator</b>(7).</p> <h2>EXAMPLE</h2>
<p>Use a command like the following to add a user to the user database inside a container run with <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1):</p>
 <pre># systemd-nspawn -D mycontainer -b systemd.run='&quot;adduser test&quot;'</pre> <p>(Note the requirement for double quoting in the command line above. The first level of quoting ('') is processed and removed by the command shell used to invoke <b>systemd-nspawn</b>. The second level of quoting (&quot;&quot;) is propagated to the kernel command line of the container and processed and removed by <b>systemd-run-generator</b>. Both together make sure both words of the specified command line <b>adduser test</b> end up in the generated unit file together and are neither split apart by the command shell nor by the generator.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b>systemd.unit</b>(5), <b>systemd.service</b>(5)</p>
