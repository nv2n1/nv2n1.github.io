---
title: "polkitd(8)"
name: "polkitd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-polkitd/"
description: "polkitd – The polkit system daemon"
---

<p>polkitd – The polkit system daemon</p> <h2>SYNOPSIS</h2>
<pre><code>polkitd</code></pre><h2>DESCRIPTION</h2>
<p><b>polkitd</b> provides the <i>org.freedesktop.PolicyKit1</i> D-Bus service on the system message bus. Users or administrators should never need to start this daemon as it will be automatically started by <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1) or <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) whenever an application calls into the service.</p>
<p><b>polkitd</b> may be configured via the <b>polkitd.conf</b>(5) configuration file.</p>
<p><b>polkitd</b> can be started as the <i>polkitd</i> system user directly, or alternatively it can be started with superuser privileges in which case it will drop privileges early by switching to that same system user.</p>
<p>See the <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8) man page for more information.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;davidz@redhat.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the polkit-devel mailing list, see <b>https://github.com/polkit-org/polkit#bugs-and-development</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8), <b><a href="/docs/linux/man/1-pkaction/">pkaction</a></b>(1), <b><a href="/docs/linux/man/1-pkcheck/">pkcheck</a></b>(1), <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), <b><a href="/docs/linux/man/1-pkttyagent/">pkttyagent</a></b>(1), <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
