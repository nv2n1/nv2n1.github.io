---
title: "x2gothinclient_update(8)"
name: "x2gothinclient_update"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gothinclient_update/"
description: "x2gothinclient_update – Updates the X2Go Thin Client configuration."
---

<p>x2gothinclient_update – Updates the X2Go Thin Client configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>x2gothinclient_update</code></pre><h2>DESCRIPTION</h2>
<p>This helper script updates the configuration of an X2Go thin client chroot environment (x2goclient startup, non-LDAP session profiles).</p> <h2>OPTIONS</h2>
<p><b>x2gothinclient_update</b> has no known options.</p> <h2>FILES</h2>
<p>/etc/x2go/x2gothinclient_settings <br/> Configuration file for x2gothinclient_* scripts.</p>
<p>/usr/share/x2go/tce/x2gothinclient_init <br/> Script that prepares tmpfs filespace on X2Go thin client startup.</p>
<p>/usr/share/x2go/tce/x2gothinclient-&lt;TC-FLAVOUR&gt;_start <br/> Script that launches and configures x2goclient in display manager or mini-desktop <br/> mode (where &lt;TC-FLAVOUR can either be &quot;displaymanager&quot; or &quot;minidesktop&quot;).</p>
<p>/usr/share/x2go/tce/x2gothinclient_sessions <br/> Session profiles for x2goclient if running in non-LDAP mode.</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
