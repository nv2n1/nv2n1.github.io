---
title: "urfkilld(8)"
name: "urfkilld"
section: "8"
letter: "u"
url: "/docs/linux/man/8-urfkilld/"
description: "urfkilld – urfkill Daemon"
---

<p>urfkilld – urfkill Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>urfkilld [--help]</code></pre><h2>DESCRIPTION</h2>
<p><i>urfkilld</i> provides the <i>org.freedesktop.URfkill</i> service on the system message bus. Users or administrators should never need to start this daemon as it will be automatically started by <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1) whenever an application calls into the <i>org.freedesktop.URfkill</i> service.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show help options.</p> <h2>AUTHOR</h2>
<p>Written by Gary Ching-Pang Lin &lt;glin@novell.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the DeviceKit mailing list, see <b>http://lists.freedesktop.org/mailman/listinfo/devkit-devel</b> on how to subscribe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-urfkill/">urfkill</a></b>(7), <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1),</p>
