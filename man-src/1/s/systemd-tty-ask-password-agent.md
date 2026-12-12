---

title: "systemd-tty-ask-password-agent(1)"
name: "systemd-tty-ask-password-agent"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-tty-ask-password-agent/"
description: "systemd-tty-ask-password-agent – List or process pending systemd password requests"
---

<p> systemd-tty-ask-password-agent &#8211; List or process pending systemd password requests </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>systemd-tty-ask-password-agent</code> [OPTIONS&#8230;] [VARIABLE=VALUE&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>systemd-tty-ask-password-agent</code></p>
<dd>is a password agent that handles password requests of the system, for example for hard disk encryption passwords or SSL certificate passwords that need to be queried at boot-time or during runtime. </dd>
<p> <code>systemd-tty-ask-password-agent</code> implements the m[blue]<code>Password Agents Specification</code>m[][1], and is one of many possible response agents which answer to queries formulated with <code><a href="/docs/linux/man/1-systemd-ask-password/">systemd-ask-password</a></code>(1).</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>--list</code></p>
<dl>
<dd> Lists all currently pending system password requests.</dd></dl>
<p> <code>--query</code></p>
<dl>
<dd> Process all currently pending system password requests by querying the user on the calling TTY.</dd></dl>
<p> <code>--watch</code></p>
<dl>
<dd> Continuously process password requests.</dd></dl>
<p> <code>--wall</code></p>
<dl>
<dd> Forward password requests to <code><a href="/docs/linux/man/1-wall/">wall</a></code>(1) instead of querying the user on the calling TTY.</dd></dl>
<p> <code>--plymouth</code></p>
<dl>
<dd> Ask question with <code><a href="/docs/linux/man/8-plymouth/">plymouth</a></code>(8) instead of querying the user on the calling TTY.</dd></dl>
<p> <code>--console</code>[=<i>DEVICE</i>]</p>
<dl>
<dd> Ask question on TTY <i>DEVICE</i> instead of querying the user on the calling TTY. If <i>DEVICE</i> is not specified, /dev/console will be used.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Print a short help text and exit.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Print a short version string and exit.</dd></dl>
<h2>EXIT STATUS</h2>
<p> On success, 0 is returned, a non-zero failure code otherwise.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-systemd/">systemd</a></code>(1), <code><a href="/docs/linux/man/1-systemctl/">systemctl</a></code>(1), <code><a href="/docs/linux/man/8-systemd-ask-password-console-service/">systemd-ask-password-console.service</a></code>(8), <code><a href="/docs/linux/man/1-wall/">wall</a></code>(1), <code><a href="/docs/linux/man/8-plymouth/">plymouth</a></code>(8)</p>
<h2>NOTES</h2>
<dl>
<dt> 1.</dt>
<dd> Password Agents Specification</dd>
<dl>
<dd> <a rel="nofollow" href="https://systemd.io/PASSWORD_AGENTS/">https://systemd.io/PASSWORD_AGENTS/</a></dd></dl>
</dl>
