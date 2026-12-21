---

title: "systemd-tty-ask-password-agent(1)"
name: "systemd-tty-ask-password-agent"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-tty-ask-password-agent/"
description: "systemd-tty-ask-password-agent – List or process pending systemd password requests"
---

<p>systemd-tty-ask-password-agent – List or process pending systemd password requests</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-tty-ask-password-agent [OPTIONS...]
    [VARIABLE=VALUE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-tty-ask-password-agent</b> is a password agent that handles password requests of the system, for example for hard disk encryption passwords or SSL certificate passwords that need to be queried at boot-time or during runtime.</p>
<p><b>systemd-tty-ask-password-agent</b> implements the <b>Password Agents Specification</b>[1], and is one of many possible response agents which answer to queries formulated with <b><a href="/docs/linux/man/1-systemd-ask-password/">systemd-ask-password</a></b>(1).</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--list</b></p>
<p>Lists all currently pending system password requests.</p><p>Added in version 186.</p> <p><b>--query</b></p>
<p>Process all currently pending system password requests by querying the user on the calling TTY.</p><p>Added in version 186.</p> <p><b>--watch</b></p>
<p>Continuously process password requests.</p><p>Added in version 186.</p> <p><b>--wall</b></p>
<p>Forward password requests to <b><a href="/docs/linux/man/1-wall/">wall</a></b>(1) instead of querying the user on the calling TTY.</p><p>Added in version 186.</p> <p><b>--plymouth</b></p>
<p>Ask question with <b><a href="/docs/linux/man/8-plymouth/">plymouth</a></b>(8) instead of querying the user on the calling TTY.</p><p>Added in version 186.</p> <p><b>--console</b>[=<i>DEVICE</i>]</p>
<p>Ask question on TTY <i>DEVICE</i> instead of querying the user on the calling TTY. If <i>DEVICE</i> is not specified, /dev/console will be used.</p><p>Added in version 186.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd-ask-password-console.service</b>(8), <b><a href="/docs/linux/man/1-wall/">wall</a></b>(1), <b><a href="/docs/linux/man/8-plymouth/">plymouth</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Password Agents Specification</dd>
</dl>
<p>https://systemd.io/PASSWORD_AGENTS/</p>
