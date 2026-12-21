---
title: "systemd-mute-console@.service(1)"
name: "systemd-mute-console-service"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-mute-console-service/"
description: "systemd-mute-console, systemd-mute-console@.service, systemd-mute-console.socket – Temporarily mute kernel log output and service manager status output to the system console"
---

<p>systemd-mute-console, systemd-mute-console@.service, systemd-mute-console.socket – Temporarily mute kernel log output and service manager status output to the system console</p> <h2>SYNOPSIS</h2>
<p>systemd-mute-console [OPTIONS...]</p><p>systemd-mute-console@.service</p><p>systemd-mute-console.socket</p><h2>DESCRIPTION</h2>
<p>The <b>systemd-mute-console</b> tool and service may be used to temporarily mute the log output of the kernel as well as the status output of the service manager to the system console. It may be used by tools running on the console to ensure their terminal output is not interrupted by unrelated messages.</p>
<p>The tool can be invoked directly in which case it will mute the two outputs and then issue an <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) &quot;READY=1&quot; notification once that is completed. On <b>SIGINT</b> or <b>SIGTERM</b> output is unmuted again. Alternatively it can be invoked via Varlink IPC.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--kernel=</b><b></b><i>bool</i>, <b>--pid1=</b><b></b><i>bool</i></p>
<p>Individually controls which output to mute. If true is specified the respective output is muted, if false the output is left as is. Defaults to true.</p><p>Added in version 259.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1)</p>
