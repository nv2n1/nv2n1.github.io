---
title: "systemd-stdio-bridge(1)"
name: "systemd-stdio-bridge"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-stdio-bridge/"
description: "systemd-stdio-bridge – D-Bus proxy"
---

<p>systemd-stdio-bridge – D-Bus proxy</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-stdio-bridge [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-stdio-bridge</b> implements a proxy between STDIN/STDOUT and a D-Bus bus. It expects to receive an open connection via STDIN/STDOUT when started, and will create a new connection to the specified bus. It will then forward messages between the two connections. This program is suitable for socket activation: the first connection may be a pipe or a socket and must be passed as either standard input, or as an open file descriptor according to the protocol described in <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3). The second connection will be made by default to the local system bus, but this can be influenced by the <b>--user</b>, <b>--system</b>, <b>--machine=</b>, and <b>--bus-path=</b> options described below.</p>
<p><b>sd-bus</b>(3) uses <b>systemd-stdio-bridge</b> to forward D-Bus connections over <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), or to connect to the bus of a different user, see <b>sd_bus_set_address</b>(3).</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--user</b></p>
<p>Talk to the service manager of the calling user, rather than the service manager of the system.</p>
<p><b>--system</b></p>
<p>Talk to the service manager of the system. This is the implied default.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>-p </b><b></b><i>PATH</i>, <b>--bus-path=</b><b></b><i>PATH</i></p>
<p>Path to the bus address. Default: &quot;unix:path=/run/dbus/system_bus_socket&quot;</p><p>Added in version 251.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Suppresses error logging on failure.</p><p>Added in version 259.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b>dbus-broker</b>(1), <b>D-Bus</b>[1], <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>D-Bus</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Software/dbus</p>
