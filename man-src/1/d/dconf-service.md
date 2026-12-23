---

title: "dconf-service(1)"
name: "dconf-service"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dconf-service/"
description: "dconf-service – D-Bus service for writes to the dconf database"
---

<p>dconf-service – D-Bus service for writes to the dconf database</p> <h2>SYNOPSIS</h2>
<pre><code>dconf-service</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dconf-service</b> program provides the <i>ca.desrt.dconf</i> name on the session or system bus. Users or administrators should never need to start the service, as it will be automatically started by <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1) whenever an application tries to write settings.</p>
<p>Reading values from the dconf database does not involve the service; it is only needed for writes. The service is stateless and can exit freely at any time (and is therefore robust against crashes).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-dconf/">dconf</a></b>(7), <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
